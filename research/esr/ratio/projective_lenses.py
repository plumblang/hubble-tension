"""Replay lens-distance likelihoods on different backgrounds with identical time delays."""

from copy import copy
from itertools import batched
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from joint import ratio
from lenses import BASE, FILES, NAMES, ZL, ZS, Kernel, Lenses, chains, template
from pair_verify import points
from releases import need, options, write
from shear_data import load
from shear_degeneracy import LCDM, Orbit
from shear_geometry import coeff, efficiency, ratios, sample
from shear_inputs import VECTORS
from shear_score import Contrast


def run(a):
    with TemporaryDirectory() as tmp:
        fresh = copy(a)
        fresh.out = Path(tmp)
        release, alt = chains(fresh)
        for name in ("lens_cuts.csv", "lens_ratio.csv"):
            if (fresh.out / name).read_bytes() != (a.out / name).read_bytes():
                raise ValueError("changed lens reduction")
    # All WFI rows with the original bin resolution. Stretching 400 cells
    # over the entire range changes resolution as well as membership.
    name = "wfi2033_dt_bic.dat"
    path = need(a, BASE, "h0licow_distance_chains/" + name, FILES[name])
    w, wgt = np.loadtxt(path, skiprows=1, delimiter=",").T
    used = w[(w > 0) & (w < 8000)]
    step = np.ptp(used) / 400
    edges = used.min() + step * np.arange(
        int(np.ceil((w.max() - used.min()) / step)) + 2
    )
    if edges[0] > w.min() or edges[-1] < w.max():
        raise ValueError("omitted tail")
    fine = Lenses([*alt.kernels[:5], Kernel(w[:, None], [edges], wgt)])
    shear = [load(a, k) for k in VECTORS]
    results, details, shapes = [], [], []
    for lo, hi in batched(points(a.out), 2):
        k = lo[1].removesuffix("_low")
        _, _, _, x, A = lo
        _, _, _, y, B = hi
        if not np.array_equal(x[:2], y[:2]) or hi[1] != k + "_high":
            raise ValueError("unpaired")
        # T_t(T_b(I))=T_(b+t)(I). Change the (unknown) strength per lens
        # redshift before summing over the calibrated lens distributions.
        t = y[-1] - x[-1]
        for d in shear:
            u, v, planes = sample(d, Orbit, x, "central")
            ref = efficiency(d, u, v, planes)
            p, q, r = sample(d, Orbit, y, "central")
            fixed = efficiency(d, p, q, r)
            new = efficiency(
                d,
                p,
                q,
                [
                    (z, mass * (1 + t * dist), cur)
                    for (z, mass, dist), (_, _, cur) in zip(planes, r, strict=True)
                ],
            )
            error = np.max(abs(ref.kernel - new.kernel))
            if error > 1.0e-10:
                raise ValueError("lensing identity")
            r1, r2, r3 = [ratios(coeff(v, d)) for v in (ref, fixed, new)]
            panel = Contrast.read(d, "small")
            shapes.append(
                [
                    k,
                    d.key,
                    *r1,
                    *r2,
                    *r3,
                    error,
                    *[panel.evaluate(v) for v in (r1, r2, r3)],
                ]
            )
        first, second = template(Orbit, x), template(Orbit, y)
        il = Orbit.evaluate(ZL, x)[1]
        delay = np.max(abs(first[:, 1] / second[:, 1] - 1))
        if (
            delay > 1.0e-12
            or max(abs(first[:, 0] / second[:, 0] - (1 + t * il))) > 1.0e-12
            or max(abs(first[:, 1] / template(LCDM, x[:2])[:, 1] - 1)) > 1.0e-12
        ):
            raise ValueError("time-delay distance")
        h1, c1 = release.profile(first, x[0])
        h2, c2 = release.profile(second, y[0])
        for mode, h, g, c, d in [
            (
                "fixed",
                x[0],
                y[0],
                release.costs(first, x[0]),
                release.costs(second, y[0]),
            ),
            ("profile", h1, h2, c1, c2),
        ]:
            extras = []
            for pipeline in (alt, fine):
                if mode == "profile":
                    t1, v1 = pipeline.profile(first, h)
                    t2, v2 = pipeline.profile(second, g)
                else:
                    t1, t2 = h, g
                    v1, v2 = pipeline.costs(first, h), pipeline.costs(second, g)
                extras.extend([t1, t2, sum(v2 - v1)])
            ca = alt.costs(first, h)
            da = alt.costs(second, g)
            if mode == "fixed" and max(abs(c[4:] - d[4:])) > 1.0e-10:
                raise ValueError("delay only")
            results.append(
                [
                    k,
                    mode,
                    ratio(Orbit, x),
                    ratio(Orbit, y),
                    A,
                    B,
                    h,
                    g,
                    delay,
                    max(abs(second[:4, 0] / first[:4, 0] - 1)),
                    sum(c),
                    sum(d),
                    sum(d - c),
                    sum(da - ca),
                    *extras,
                    step,
                    np.ptp(w) / 400,
                ]
            )
            for i, name in enumerate(NAMES):
                details.append(
                    [
                        k,
                        mode,
                        name,
                        ZL[i],
                        ZS[i],
                        int(i < 4),
                        *first[i] / h,
                        *second[i] / g,
                        c[i],
                        d[i],
                        d[i] - c[i],
                    ]
                )
    write(
        a.out / "projective_lenses.csv",
        "case hmode R_low R_high A_low A_high H_low H_high max_delay_shape_error max_deflector_shift cost_low cost_high delta alternate_at_primary H_all_low H_all_high delta_all H_fine_low H_fine_high delta_fine width_kept width_all",
        results,
    )
    write(
        a.out / "projective_distances.csv",
        "case hmode lens zl zs use_deflector Dd_low Ddt_low Dd_high Ddt_high cost_low cost_high delta",
        details,
    )
    write(
        a.out / "projective_kernels.csv",
        "case selection first1 first2 second1 second2 mapped1 mapped2 error cost_first cost_second cost_mapped",
        shapes,
    )


if __name__ == "__main__":
    run(options())
