"""Candidate-by-candidate influence of the measured galaxy windows."""

import numpy as np
from scipy.sparse import csr_matrix

from cluster_fit import table
from continuation import radial
from galaxy_bounds import WEIGHTS, floor_data, links, project, response, width
from radial_evaluate import parameters
from radial_local_proof import curves
from radial_network import FIDS, SPEED, TARGET, inputs
from releases import MODELS, options, write
from resolving import retained

# These mappings use the actual pre-reconstruction survey selection. No
# DR1-only stand-in for the combined LRG3+ELG1 or for DR2 enters the scores.
SELECTIONS = {
    "boss": ["boss1", "boss2", "boss3"],
    "boss_plus": ["boss1", "boss2", "boss3"],
    "sdss": ["boss1", "boss2", "lrg16", "qso16"],
    "plus": ["boss1", "boss2", "lrg16", "qso16"],
    "dr1": ["lrg1", "lrg2", None, "elg2", None],
}


def histories(a):
    for (s, k), (_, t, A) in retained(a).items():
        yield ("retained", s, k), MODELS[k], t, A
    for source in ("joint", "extreme", "scalar"):
        for row in table(a.out / ("radial_" + source + ".csv")):
            if source == "joint" and (row["mode"] != "linked" or row["slope"] != "1"):
                continue
            t = parameters(row)
            A = float(row["A"])
            key = (
                source + row.get("side", "") + row.get("dust", ""),
                row["sample"],
                row["model"],
            )
            yield key, MODELS[row["model"]], t, A
    for row, m, v in curves(a):
        if row["scope"] != "joint":
            continue
        t = np.array(v[:-1], float)
        yield ("local", row["sample"], "spline" + row["id"]), m, t, float(v[-1])


def points(key, m, t, z):
    if key[0] == "local":
        return m.radial(z)(t)[0]
    return radial(m, t, z)


def cases(out):
    data = inputs(out)[0]
    return [
        (name, r)
        for k, s in SELECTIONS.items()
        for name, r in zip(s, data[k], strict=True)
        if name is not None
    ]


def matrices(a, kernels):
    # A common design keeps the same fiducial coordinates for every history.
    pairings = [(name, r.z) for name, r in cases(a.out)]
    for obs in links(a):
        pairings += [(obs.left, obs.zl), (obs.right, obs.zh)]
    pairings = sorted(set(pairings))
    z = np.unique(
        np.concatenate(
            [TARGET, [p for _, p in pairings], *[v[0] for v in kernels.values()]]
        )
    )

    def stack(mode, form):
        row, col, coef = [], [], []
        for j, (k, v) in enumerate(pairings):
            if mode == "point":
                x, w = [v], [1.0]
            else:
                x, w = project(kernels, (k, mode, form), v)
            row.extend([j] * len(w))
            col.extend(np.searchsorted(z, x))
            coef.extend(w)
        return csr_matrix((coef, (row, col)), shape=(len(pairings), len(z)))

    return (
        z,
        pairings,
        {
            (mode, tag): stack(mode, tag)
            for mode, tag in [
                ("point", "point"),
                *((k, t) for k in WEIGHTS for t in ("center", "path")),
            ]
        },
    )


def residual(r, U):
    predict = SPEED / (FIDS * U) if r.direct else U
    return (predict - r.value) / r.sd


def run(a):
    kernels = response(a.out)
    z, keys, H = matrices(a, kernels)
    u, h = floor_data(a.out)
    samples = cases(a.out)
    refs = list(links(a))
    rows, changes = [], []
    for key, m, t, A in histories(a):
        r = points(key, m, t, z)
        if np.min(r) <= 0 or not np.all(np.isfinite(r)):
            raise ValueError(key)
        lo, hi = r[np.searchsorted(z, TARGET)]
        prev = {}
        for (mode, tag), W in H.items():
            U = dict(zip(keys, A * (W @ r), strict=True))
            if not prev:
                prev = U
            one, two = U["boss2", 0.51], U["lrg1", 0.51]
            score = [(abs(residual(v, U[n, v.z])), v.key) for n, v in samples]
            bias = [(abs(np.log(U[n, v.z] / prev[n, v.z])), v.key) for n, v in samples]
            ratios = [U[L.right, L.zh] / U[L.left, L.zl] for L in refs]
            rows.append(
                [
                    *key,
                    mode,
                    tag,
                    hi / lo,
                    A,
                    one,
                    two,
                    residual(h, one),
                    residual(u, two),
                    two / one,
                    width(u, h, two / one),
                    *max(score),
                    *max(bias),
                    *ratios,
                ]
            )
            if tag == "path" and mode == "radial":
                for n, v in samples:
                    b, p = prev[n, v.z], U[n, v.z]
                    changes.append(
                        [
                            *key,
                            n,
                            v.key,
                            v.z,
                            b,
                            p,
                            np.log(p / b),
                            residual(v, b),
                            residual(v, p),
                        ]
                    )
    write(
        a.out / "galaxy_projection.csv",
        "stage sample model mode kernel R A boss dr1 boss_sigma dr1_sigma floor_ratio floor_width max_sigma worst max_log_shift shifted "
        + " ".join("R_" + L.name for L in refs),
        rows,
    )
    write(
        a.out / "galaxy_shifts.csv",
        "stage sample model catalog datum z U_point U_path log_shift old_sigma new_sigma",
        changes,
    )
    print(len(rows), len(changes))


if __name__ == "__main__":
    run(options())
