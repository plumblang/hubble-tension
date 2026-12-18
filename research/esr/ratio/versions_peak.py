"""Control the catalogue and count reduction in the same mock-trained DR1 ratio fit."""

import numpy as np

from cluster_fit import table
from multipoles import field, sources
from peaks import BASELINES, Peak, Q, clipped, extend, fid, summarize
from releases import options, write
from versions_inputs import TRACERS, inputs


def data(a):
    inputs(a)
    tags = tuple(TRACERS.values())
    sources(a, data_tags=tags, mock_tags=tags)
    for stage, folder in (("first", a.cache / "data_v1.2"), ("later", a.cache)):
        yield (
            stage,
            {k: field(a, tag, 1000, measurement=folder) for k, tag in TRACERS.items()},
        )


def run(a):
    profiles, deltas, summary, rows = [], [], [], []
    saved = {}
    current = {r["fit"]: r for r in table(a.out / "peak_extend.csv")}
    for stage, values in data(a):
        for k, d in values.items():
            if stage == "first":
                saved[k] = d
            old = saved[k]
            for m, ell in enumerate([0, 2, 4]):
                for j in range(5, 50):
                    r = d.recovered[m, j]
                    shifted = r - old.recovered[m, j]
                    deltas.append(
                        [
                            stage,
                            k,
                            d.z,
                            ell,
                            j * 4 + 2,
                            r,
                            d.obs[m, j],
                            shifted,
                            np.sqrt(d.cov[m * 45 + j - 5, m * 45 + j - 5]),
                        ]
                    )
        for choice, par in BASELINES.items():
            pair = []
            for k, d in values.items():
                p = Peak(d, par).evaluate()
                if k != "lrg1":
                    pair.append(p)
                x, y, h, _, loss = p.stats()
                edge = clipped(p.best) | clipped(p.perp)
                limit = np.quantile(loss[1:-1], 0.95, method="higher")
                rows.append(
                    [
                        stage,
                        choice,
                        k,
                        d.z,
                        x[0],
                        y[0],
                        h[0],
                        int(edge[0]),
                        loss[0],
                        limit,
                        np.mean(edge[1:-1]),
                        *p.kernel,
                        p.mean_misfit,
                        np.max(abs(d.recovered[:, 5:] - d.obs[:, 5:])),
                        p.integration_gap,
                    ]
                )
                for i, q in enumerate(Q):
                    profiles.append(
                        [
                            stage,
                            choice,
                            k,
                            q,
                            h[0] - p.radial[0, i],
                            Q[p.per_index[0, i]],
                        ]
                    )
            z = [p.d.z for p in pair]
            scale = fid(z[1]) / fid(z[0])
            _, obs, _, _ = summarize(a, choice, pair, z, scale)
            expanded, _ = extend(choice, pair, scale)
            if (
                stage == "later"
                and abs(float(current[choice]["refined_R"]) - expanded[1]) > 1.0e-8
            ):
                raise ValueError("changed original fit")
            summary.append([stage, *obs[0][:17], *expanded[1:]])
    write(
        a.out / "versions_counts.csv",
        "product tracer z ell separation reconstructed supplied change sd",
        deltas,
    )
    write(
        a.out / "versions_peak.csv",
        "product fit tracer z radial transverse power edge loss_fid mock95 mock_edge center width contrast anisotropy training count_error angular",
        rows,
    )
    write(
        a.out / "versions_profiles.csv",
        "product fit tracer radial loss transverse",
        profiles,
    )
    write(
        a.out / "versions_ratios.csv",
        "product fit z_low z_high fiducial R edge loss_at_fid lo1 hi1 clipped1 lo3p84 hi3p84 clipped3p84 lo_mock hi_mock clipped_mock mock_cut refined_R a_l b_l gain_l a_h b_h gain_h expanded_lo1 expanded_hi1 expanded_clipped1 expanded_lo3p84 expanded_hi3p84 expanded_clipped3p84",
        summary,
    )


if __name__ == "__main__":
    run(options())
