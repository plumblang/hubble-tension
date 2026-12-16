"""Decode the conditional host-local factor in the released Cepheid covariance."""

from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction as F

import numpy as np

import metal_covariance as metal
from information import _axis_bytes, _fits_bytes
from panel_rows import ENHANCEMENT, inj, packed, require

N = metal.N
HOSTS = 38
WITHIN = 228209
SCALE = 5000


def local_product(k):
    # The local product is rounded before adding the binary64 abundance term.
    loading = np.float32(k / 1000) * np.float32(0.2)
    return np.outer(loading, loading).astype(float)


def edge(observed, abundance):
    """Enclose |k_i k_j| under the stated millimagnitude grid hypothesis."""
    x = abs(F(float(observed)) - F(float(abundance))) * SCALE**2
    error = (2 * x + abs(F(float(abundance))) * SCALE**2) / 10**6
    require(x > error, "unidentified local sign")
    return x - error, x + error


def certify_grid(block, global_term, k):
    require(np.all((0 < np.abs(k)) & (np.abs(k) <= 10000)), "local grid domain")
    pivot = np.argsort(-abs(k), kind="stable")[:3]
    require(k[pivot[0]] > 0, "local sign convention")
    for i, key in enumerate(map(int, k)):
        j, third = [p for p in pivot if p != i][:2]
        (a, b), (c, d), (e, f) = [
            edge(block[r, s], global_term[r, s])
            for r, s in ((i, j), (i, third), (j, third))
        ]
        require(
            (abs(key) - F(1, 2)) ** 2
            < a * c / f
            <= b * d / e
            < (abs(key) + F(1, 2)) ** 2,
            "ambiguous local grid",
        )


def recover(block, global_term):
    require(block.shape == global_term.shape and len(block) >= 3, "need local triples")
    np.testing.assert_array_equal(block, block.T)
    rem = block - global_term
    np.fill_diagonal(rem, 0)
    i, j, third = np.argsort(-np.linalg.norm(rem, axis=0), kind="stable")[:3]
    require(rem[i, j] * rem[i, third] * rem[j, third] > 0, "inconsistent local triplet")
    scale = np.sqrt(rem[i, j] * rem[i, third] / rem[j, third])
    candidate = rem[i] / scale
    candidate[i] = scale
    k = np.rint(SCALE * candidate).astype(np.int64)
    if k[np.argmax(abs(k))] < 0:
        k = -k
    certify_grid(block, global_term, k)
    reconstructed = np.float32(global_term + local_product(k))
    outside = ~np.eye(len(k), dtype=bool)
    require(
        np.array_equal(block[outside], reconstructed[outside]), "within-host mismatch"
    )
    require(
        np.all(block.diagonal() > reconstructed.diagonal()),
        "nonpositive diagonal remainder",
    )
    return k


def decode(r22):
    panel, groups, _, base, v = metal.raw_design(r22)
    delta = metal.offsets(base, metal.extract(v, groups))
    require(metal.mismatches(v, groups, delta, metal.SCALE**2) == 0, "abundance factor")
    keys = np.zeros(N, dtype=np.int64)
    pairs = 0
    for h in range(HOSTS):
        idx = np.flatnonzero(groups == h)
        term = np.outer(delta[idx], delta[idx]) * metal.SCALE**2
        keys[idx] = recover(v[np.ix_(idx, idx)], term)
        pairs += len(idx) * (len(idx) - 1) // 2
    require(pairs == WITHIN and pairs + metal.SLOTS == N * (N - 1) // 2, "pair count")
    return panel.names[:HOSTS], groups, keys


@dataclass(frozen=True)
class System:
    hosts: tuple[str, ...]
    groups: np.ndarray
    keys: np.ndarray
    names: tuple[str, ...]
    field: tuple
    active: np.ndarray
    keep: np.ndarray
    x: np.ndarray
    y: np.ndarray
    v: np.ndarray
    signal: np.ndarray

    @property
    def u(self):
        # A dyadic rescaling keeps the integer shape exact in binary32.
        u = np.zeros((len(self.x), HOSTS))
        u[np.arange(N), self.groups] = self.keys / 1024
        return u

    @property
    def columns(self):
        return [f"beta_{j:02d}" for j in range(46) if j != 42] + [
            "sky_" + h for h in self.hosts
        ]

    def raw(self):
        labels = [f"r22_{i:04d}" for i in self.keep]
        yield "equations.json", _axis_bytes("equations", labels, "ladder.equation")
        yield (
            "unknowns.json",
            _axis_bytes("unknowns", self.columns, "ladder.coefficient"),
        )
        yield (
            "ordinary.json",
            _axis_bytes("ordinary", self.columns[:45], "ladder.coefficient"),
        )
        yield "design.fits", _fits_bytes(np.column_stack((self.x, self.u)).T)
        yield "original.fits", _fits_bytes(self.x.T)
        yield "metric.fits", _fits_bytes(self.v)
        yield "observed.fits", _fits_bytes(self.y)
        yield (
            "rows.csv",
            packed(
                "id row host background period potential",
                (
                    (
                        tag,
                        j,
                        int(self.groups[i]) + 1 if i < N else 0,
                        self.keys[i] if i < N else 0,
                        format(Decimal.from_float(self.x[i, 41]), "f")
                        if i < 2150
                        else 0,
                        self.field[self.groups[i]] if i < 2150 else 0,
                    )
                    for i, (tag, j) in enumerate(zip(labels, self.keep, strict=True))
                ),
            ).encode(),
        )


def build(r22):
    hosts, groups, keys = decode(r22)
    names, _, slope, _ = inj.population(r22)
    fields, cut, active = inj.central_potential(r22, set(names))
    require(
        tuple(sorted(set(names))) + ("N4258",) == hosts and cut == Decimal("-8.31085"),
        "host order or cut",
    )
    y, x, v, keep = inj.r22_inputs(r22)
    x = np.delete(x[keep], 42, axis=1)
    np.testing.assert_array_equal(x[:N, :38], groups[:, None] == np.arange(38))
    np.testing.assert_array_equal(np.array(hosts)[groups[:2150]], names)
    mask = np.array([h in active for h in hosts])
    require(
        not mask[-1] and mask.sum() == 28 and mask[groups].sum() == 1555,
        "field assignment",
    )
    signal = np.zeros(len(keep))
    signal[:2150] = 2.5 * np.log10(1 + float(ENHANCEMENT)) * slope * mask[groups[:2150]]
    return System(
        hosts,
        groups,
        keys,
        tuple(names),
        tuple(fields[h] for h in hosts),
        mask,
        keep,
        x,
        y[keep],
        v[np.ix_(keep, keep)],
        signal,
    )
