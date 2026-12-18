"""Compare the angular and radial peaks in every DR1 combined-cap count product."""

from dataclasses import dataclass
from math import ceil

import numpy as np

from curved import bound
from extra_clusters import TRACERS, fetch_all
from multipoles import TAGS, field, source_check, sources
from peaks import BASELINES, I0, MK, OM, Peak, Q, clipped
from releases import MODELS, options, write

CATALOGS = {
    "lrg2": (TAGS[0], TAGS[0]),
    "qso": (TAGS[1], TAGS[1]),
    **TRACERS,
}
SETS = {
    "aligned": ("lrg1", "lrg2", "lrg3", "qso"),
    "extended": ("bgs", "lrg1", "lrg2", "lrg3_elg1", "elg2", "qso"),
}
TRIALS = 1000 - MK


def baseline(z):
    r, d = MODELS["lcdm"].evaluate(np.atleast_1d(z), np.array([70.0, OM]))
    return r, d


def limit(y, n=1):
    rank = ceil((len(y) + 1) * (1 - 0.05 / n))
    return np.sort(y)[rank - 1]


def optimum(power):
    y = power.reshape(len(power), -1)
    j = np.argmax(y, axis=1)
    a, b = np.unravel_index(j, power.shape[1:])
    best = y[np.arange(len(y)), j]
    return Q[a], Q[b], best, clipped(a) | clipped(b)


def extent(loss, cut, fid):
    u, v = np.nonzero(loss <= cut)
    if not len(u):
        raise ValueError("empty peak contour")
    ap = Q[v] / Q[u] * fid
    return [ap.min(), ap.max(), int(np.any(clipped(u) | clipped(v)))]


def injection(p, F, threshold, name, variant, scale):
    # Fixed grid for both the observed statistic and its injection diagnostic.
    ratio = threshold / F
    a = scale * ratio ** (-2 / 3)
    b = scale * ratio ** (1 / 3)
    if not Q[0] < min(a, b) <= max(a, b) < Q[-1]:
        raise ValueError("AP injection outside grid")
    data = p.mock[MK:] + p.signal(a, b) - p.truth
    _, _, many = p.surfaces(data)
    outside = Q[None, :] < ratio * Q[:, None]

    def dev(powers):
        return np.amax(powers, axis=(1, 2)) - np.amax(powers[:, ~outside], axis=1)

    target = dev(p.power[:1])[0]
    devs = dev(many)
    x, y, _, edge = optimum(many)
    return [
        name,
        variant,
        scale,
        a,
        b,
        threshold,
        target,
        int((devs >= target).sum()),
        len(devs),
        limit(devs),
        *np.quantile(F * y / x, [0.16, 0.5, 0.84]),
        np.mean(edge),
    ]


@dataclass
class Measurements:
    observed: list
    models: list
    validation: list
    profiles: list
    response: list

    def add(self, name, d):
        r, D = baseline(d.z)
        F = (D / r).item()
        gap = np.max(abs(d.recovered[:, 5:] - d.obs[:, 5:]))
        for j in range(3):
            for i in range(5, 50):
                x = d.mocks[:, j, i]
                self.observed.append(
                    [
                        name,
                        2 * j,
                        2 + i * 4,
                        d.recovered[j, i],
                        d.obs[j, i],
                        x[:MK].mean(),
                        x[MK:].mean(),
                        x[MK:].std(ddof=1),
                        np.sqrt(d.cov[45 * j + i - 5, 45 * j + i - 5]),
                    ]
                )
        for variant, basis in BASELINES.items():
            p = Peak(d, basis).evaluate()
            a, b, top, edge = optimum(p.power)
            sl = slice(1, -1)
            loss = top[:, None, None] - p.power
            ap0 = np.diagonal(loss, axis1=1, axis2=2).min(axis=1)
            joint = loss[:, I0, I0]
            cut = limit(ap0[sl])
            radial = loss[0].min(axis=1)
            if variant == "base":
                for i in range(TRIALS):
                    self.validation.append(
                        [
                            name,
                            i + MK + 1,
                            d.mock_z[i + MK],
                            a[i + 1],
                            b[i + 1],
                            int(edge[i + 1]),
                            joint[i + 1],
                            ap0[i + 1],
                        ]
                    )
            for i, x in enumerate(Q):
                self.profiles.append(
                    [
                        name,
                        variant,
                        x,
                        radial[i],
                        *(format(v, ".15g") for v in loss[0, i]),
                    ]
                )
            mask = CATALOGS[name]
            self.models.append(
                [
                    name,
                    variant,
                    int(mask[0] == mask[1]),
                    d.z,
                    d.mock_z.mean(),
                    gap,
                    *p.kernel,
                    p.active,
                    p.mean_misfit,
                    p.integration_gap,
                    a[0],
                    b[0],
                    F,
                    b[0] / a[0] * F,
                    edge[0].item() * 1,
                    top[0],
                    np.mean(edge[sl]),
                    np.median(b[sl] / a[sl]),
                    limit(joint[sl]),
                    limit(joint[sl], 4),
                    limit(joint[sl], 6),
                    cut,
                    *extent(loss[0], cut, F),
                    *extent(loss[0], 3.84145882, F),
                ]
            )
            if d.z >= 0.706:
                split, m = bound(d.z, 0, 0.6)
                if split > 0.36:
                    raise ValueError("tangent")
                for scale in [0.97, 1.0, 1.03]:
                    self.response.append(injection(p, F, m, name, variant, scale))
            print(
                name,
                variant,
                "observed F",
                F * b[0] / a[0],
                "mock cutoff",
                cut,
                flush=True,
            )

    def save(self, out):
        write(
            out / "cluster_observables.csv",
            "tracer ell s reconstructed published train eval sd rascalc",
            self.observed,
        )
        write(
            out / "cluster_peaks.csv",
            "tracer fit mock_match z mock_z max_difference centre width height anisotropy active mean_loss quadrature_gap parallel transverse F_fid F edge power mock_edge relative_ap_median cut95 cut4 cut6 cutAP loAP hiAP edgeAP lo3p84 hi3p84 edge3p84",
            self.models,
        )
        write(
            out / "cluster_tiles.csv",
            "tracer fit parallel radial_min "
            + " ".join(f"perp_{i}" for i in range(150, 251)),
            self.profiles,
        )
        write(
            out / "cluster_injections.csv",
            "tracer fit scale parallel transverse minimum delta exceeds n cutoff lo mid hi edge",
            self.response,
        )
        write(
            out / "cluster_mocks.csv",
            "tracer mock z parallel transverse edge joint_loss ap_loss",
            self.validation,
        )


def run(args):
    source_check(args)
    sources(args)
    fetch_all(args)
    out = Measurements([], [], [], [], [])
    for name, (tag, mock) in CATALOGS.items():
        out.add(name, field(args, tag, 1000, mock))
    out.save(args.out)


if __name__ == "__main__":
    run(options())
