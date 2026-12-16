"""Conditional Pantheon+ calibrator contrasts at the original fixed points."""

import argparse
import csv
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import cho_factor, cho_solve


HERE = Path(__file__).resolve().parent
HUBBLE = HERE.parents[1]
PLUMB = HUBBLE.parent / "plumb"
EDGES = np.array(
    [
        0.010,
        0.018,
        0.025,
        0.033,
        0.045,
        0.065,
        0.100,
        0.145,
        0.195,
        0.250,
        0.310,
        0.375,
        0.445,
        0.520,
        0.600,
        0.700,
        0.820,
        0.980,
        1.250,
        1.600,
        2.350,
    ]
)
PINS = {
    "Pantheon+SH0ES.dat": "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8",
    "Pantheon+SH0ES_STAT+SYS.cov": "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc",
    "attachments.csv": "2943275b367fe67f8fa6740d75be9b21290b57ba77bb3bfa9809cfe66d433f37",
    "profiles.csv": "c9e8e917984d29409bd9cd72a6f3604307ded3dabba2479cb9b7e50c9812ef27",
    "candidate-order.csv": "64bc920e6ac046e6392e806a1828224df06612f1f940ba2f7e89546283e06cf8",
    "pantheon_disjoint_means.json": "15be058c1a2056817b5fa76661fa49e49a7fb4585898f53a30935df527c9993e",
    "pantheon_disjoint_axes.json": "a91a6a3131257f4f879dc9836784a623e4ee0f99d743ae3d3bd99687d5ad7704",
    "pantheon_disjoint_cov.csv": "bd971569fe9f5e294d53ab003ea29e865efaacf1d925cac94bee555b06918b27",
    "pantheon_calibrator_mean.json": "4080c9fbcdd2ec927fc3d936ff706f72a40ae5a2ba74bd86716eaa30a20093be",
    "pantheon_calibrator_cov.csv": "696d9043d18ad454ba3f0a7bf5ba35b0d29705856754d8c2d1d9da22eaf5c974",
    "pantheon_calibrator_shape_cross.csv": "b8c38701ccd61ddd11b89a2a68b1fddcf725b6d96b8f77de2d99b7ee277c7cbb",
    "bins.csv": "5f57cbc4f4bee44ff82eb3a13d31884df12f40ba30b04aee289f4a66d56f7e6a",
    "mapped_shape_cov.csv": "57f576a6c332b1834822307424b9d2225ffb3a66820f47d5746b50eb625e392e",
    "reduction.csv": "467a309450c21c9f4145fe1b0045fb9ec6f2362f501e7c504feeefdbc94cbdf2",
}
X_EXPECTED = {
    "unshifted": "0",
    "uniform": "0.032",
    "sharp": "0.03555758158895572",
    "weak": "0.09491082847878762",
    "first": "0.14917814325088674",
    "wide": "0.14261640133258036",
}


def pinned(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Pinned input changed: {path}")
    return path


def table(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def distance_modulus(z_hd, z_hel, omega_m, h0, nodes):
    """Flat matter + Lambda distance; 24 nodes for reduction, 8 for theory."""
    x, w = np.polynomial.legendre.leggauss(nodes)
    u = np.asarray(z_hd)[:, None] * (1 + x)[None, :] / 2
    chi = (
        np.asarray(z_hd)
        / 2
        * np.sum(w[None, :] / np.sqrt(omega_m * (1 + u) ** 3 + 1 - omega_m), axis=1)
    )
    return 5 * np.log10(299792.458 / h0 * (1 + np.asarray(z_hel)) * chi) + 25


def matter_fraction():
    # std.thermo and std.cosmology.recombination, with their exact SI constants.
    c, g, k, h, au = (
        299792458.0,
        6.67430e-11,
        1.380649e-23,
        6.62607015e-34,
        149597870700.0,
    )
    mpc = 1e6 * 648000 * au / math.pi
    h100 = 100000 / mpc
    gamma = (
        8
        * math.pi**5
        * (k * 2.7255) ** 4
        / (15 * h**3 * c**5)
        * 8
        * math.pi
        * g
        / (3 * h100**2)
    )
    one = gamma * 7 / 8 * (4 / 11) ** (4 / 3)
    return (0.1398 + math.hypot(one, 0.000644)) / 0.6834**2


def source(raw):
    path = pinned(raw / "Pantheon+SH0ES.dat", PINS["Pantheon+SH0ES.dat"])
    lines = [line.split() for line in path.read_text().splitlines() if line.strip()]
    rows = [dict(zip(lines[0], fields, strict=True)) for fields in lines[1:]]
    if len(rows) != 1701:
        raise ValueError("Wrong table length")
    cal = np.array([i for i, row in enumerate(rows) if row["IS_CALIBRATOR"] == "1"])
    flagged = {
        r["CID"]
        for r in rows
        if r["IS_CALIBRATOR"] == "1" or r["USED_IN_SH0ES_HF"] == "1"
    }
    keep = np.array(
        [
            i
            for i, row in enumerate(rows)
            if row["CID"] not in flagged and Decimal(row["zHD"]) > Decimal("0.01")
        ]
    )
    if (len(cal), len(keep), len(flagged)) != (77, 1298, 281):
        raise ValueError("Unexpected calibrator or shape selection")
    values = np.fromfile(
        pinned(
            raw / "Pantheon+SH0ES_STAT+SYS.cov", PINS["Pantheon+SH0ES_STAT+SYS.cov"]
        ),
        sep=" ",
    )
    if values.size != 1 + 1701**2 or values[0] != 1701:
        raise ValueError("Wrong covariance shape")
    matrix = values[1:].reshape(1701, 1701)
    return rows, cal, keep, (matrix + matrix.T) / 2


def inputs(hubble, rows, cal):
    prior = hubble / "research/stellar_residuals"
    attachments = table(pinned(prior / "attachments.csv", PINS["attachments.csv"]))
    profiles = table(pinned(prior / "profiles.csv", PINS["profiles.csv"]))
    order = table(
        pinned(
            hubble / "research/pantheon_axes/candidate-order.csv",
            PINS["candidate-order.csv"],
        )
    )
    q = np.array([int(r["covariance_index"]) for r in order])
    if (
        [int(r["index"]) for r in attachments] != cal.tolist()
        or [int(r["q00"]) for r in attachments] != q[cal].tolist()
        or sorted(q) != list(range(1701))
        or any(rows[i]["zHD"] != rows[j]["zHD"] for i, j in enumerate(q))
    ):
        raise ValueError("Assignment disagrees with pinned catalogue")
    if {r["case"]: r["x"] for r in profiles} != X_EXPECTED:
        raise ValueError("Fixed point changed")
    return attachments, profiles, q


def project(rows, cal, keep, cov, assignment):
    cal_slots, shape_slots = assignment[cal], assignment[keep]
    cc = cov[np.ix_(cal_slots, cal_slots)]
    ss = cov[np.ix_(shape_slots, shape_slots)]
    cs = cov[np.ix_(cal_slots, shape_slots)]
    w = cho_solve(cho_factor(cc), np.ones(77))
    w /= w.sum()
    z = np.array([float(rows[i]["zHD"]) for i in keep])
    zh = np.array([float(rows[i]["zHEL"]) for i in keep])
    membership = np.digitize(z, EDGES) - 1
    if min(membership) != 0 or max(membership) != 19:
        raise ValueError("Shape row outside bins")
    design = np.eye(20)[membership]
    by_diag = 1 / np.diag(ss)
    zbin = np.array(
        [
            np.sum(z[membership == j] * by_diag[membership == j])
            / sum(by_diag[membership == j])
            for j in range(20)
        ]
    )
    solved = cho_solve(cho_factor(ss), design)
    k = np.linalg.inv(design.T @ solved)
    k = (k + k.T) / 2
    ws = k @ solved.T
    baseline = distance_modulus(z, zh, 0.3, 70, 24) - design @ distance_modulus(
        zbin, zbin, 0.3, 70, 24
    )
    obs_shape = ws @ (np.array([float(rows[i]["m_b_corr"]) for i in keep]) - baseline)
    obs_cal = np.array(
        [float(rows[i]["m_b_corr"]) - float(rows[i]["CEPH_DIST"]) for i in cal]
    )
    cross = cs @ ws.T
    return dict(
        cc=cc,
        k=k,
        cross=cross,
        w=w,
        zbin=zbin,
        shape=obs_shape,
        cal=obs_cal,
        scalar=float(w @ obs_cal),
        scalar_var=float(w @ cc @ w),
    )


def check_projection(arm, projection, plumb, hubble=HUBBLE):
    p = projection
    if arm == "positional":
        data = plumb / "std/data"
        observed = json.loads(
            pinned(
                data / "pantheon_disjoint_means.json",
                PINS["pantheon_disjoint_means.json"],
            ).read_text()
        )
        expected = np.array([float(r["values"]["value"]) for r in observed["rows"]])
        axes = json.loads(
            pinned(
                data / "pantheon_disjoint_axes.json",
                PINS["pantheon_disjoint_axes.json"],
            ).read_text()
        )
        redshifts = np.array(
            [float(a["coordinate"].split("=")[1]) for a in axes["items"]]
        )
        covariance = np.loadtxt(
            pinned(
                data / "pantheon_disjoint_cov.csv", PINS["pantheon_disjoint_cov.csv"]
            ),
            delimiter=",",
        )
        scalar = float(
            json.loads(
                pinned(
                    data / "pantheon_calibrator_mean.json",
                    PINS["pantheon_calibrator_mean.json"],
                ).read_text()
            )["rows"][0]["values"]["value"]
        )
        variance = float(
            np.loadtxt(
                pinned(
                    data / "pantheon_calibrator_cov.csv",
                    PINS["pantheon_calibrator_cov.csv"],
                ),
                delimiter=",",
            )
        )
        cross = np.loadtxt(
            pinned(
                data / "pantheon_calibrator_shape_cross.csv",
                PINS["pantheon_calibrator_shape_cross.csv"],
            ),
            delimiter=",",
        )
        np.testing.assert_allclose(p["shape"], expected, atol=6e-10, rtol=0)
        np.testing.assert_allclose(p["zbin"], redshifts, atol=5.1e-9, rtol=0)
        np.testing.assert_allclose(p["k"], covariance, atol=2e-15, rtol=5e-10)
        np.testing.assert_allclose(p["w"] @ p["cross"], cross, atol=2e-15, rtol=5e-10)
        np.testing.assert_allclose(p["scalar"], scalar, atol=6e-10, rtol=0)
        np.testing.assert_allclose(p["scalar_var"], variance, atol=2e-15, rtol=5e-10)
    else:
        impact = hubble / "research/pantheon_impact/results"
        bins = [
            r
            for r in table(pinned(impact / "bins.csv", PINS["bins.csv"]))
            if r["arm"] == "mapped"
        ]
        np.testing.assert_allclose(
            p["shape"], [float(r["mag"]) for r in bins], atol=6e-10, rtol=0
        )
        np.testing.assert_allclose(
            p["zbin"], [float(r["z"]) for r in bins], atol=5.1e-9, rtol=0
        )
        np.testing.assert_allclose(
            p["w"] @ p["cross"],
            [float(r["cross_mag2"]) for r in bins],
            atol=6e-15,
            rtol=5e-9,
        )
        np.testing.assert_allclose(
            p["k"],
            np.loadtxt(
                pinned(impact / "mapped_shape_cov.csv", PINS["mapped_shape_cov.csv"]),
                delimiter=",",
            ),
            atol=2e-15,
            rtol=5e-10,
        )
        stats = {
            r["arm"]: r
            for r in table(pinned(impact / "reduction.csv", PINS["reduction.csv"]))
        }["mapped"]
        np.testing.assert_allclose(
            p["scalar"], float(stats["calibrator_mag"]), atol=6e-10, rtol=0
        )
        np.testing.assert_allclose(
            np.sqrt(p["scalar_var"]), float(stats["sigma_mag"]), atol=6e-10, rtol=0
        )


def fixed_shape(zbin):
    # The original fixed audits all share this background; only the Cepheid step changes.
    z = np.round(zbin, 8)
    return -19.408 + distance_modulus(z, z, matter_fraction(), 68.34, 8)


def scores(p, mask, step, shape_prediction):
    return contrast_scores(p, p["cal"] - step * mask + 19.408, shape_prediction)


def contrast_scores(p, e_cal, shape_prediction):
    """Factor the 97-coordinate score for the supplied calibration residual."""
    cc, k, c, w = (p[key] for key in ("cc", "k", "cross", "w"))
    e_shape = p["shape"] - shape_prediction
    residual = np.r_[e_cal, e_shape]
    full_cov = np.block([[cc, c], [c.T, k]])
    full = float(residual @ cho_solve(cho_factor(full_cov), residual))

    # The retained coordinates are the marginal GLS intercept and the 20 shape bins.
    ucov = np.block(
        [[np.array([[p["scalar_var"]]]), (w @ c)[None, :]], [(w @ c)[:, None], k]]
    )
    eu = np.r_[w @ e_cal, e_shape]
    compressed = float(eu @ cho_solve(cho_factor(ucov), eu))
    d = np.diff(np.eye(77), axis=0)
    et = d @ e_cal
    tu = np.column_stack((d @ cc @ w, d @ c))
    u_factor = cho_factor(ucov)
    innovation = et - tu @ cho_solve(u_factor, eu)
    conditional_cov = d @ cc @ d.T - tu @ cho_solve(u_factor, tu.T)
    conditional_cov = (conditional_cov + conditional_cov.T) / 2
    conditional = float(innovation @ cho_solve(cho_factor(conditional_cov), innovation))
    if abs(full - compressed - conditional) > 2e-8:
        raise ValueError("Gaussian decomposition failed")
    if np.max(abs(d @ cc @ w)) > 2e-14:
        raise ValueError("Contrasts are not orthogonal to the scalar")
    scalar = float((w @ e_cal) ** 2 / p["scalar_var"])
    marginal = float(e_cal @ cho_solve(cho_factor(cc), e_cal))
    return dict(
        scalar=scalar,
        shape=float(e_shape @ cho_solve(cho_factor(k), e_shape)),
        compressed=compressed,
        conditional=conditional,
        full=full,
        marginal=marginal,
        marginal_profile=marginal - scalar,
        innovation_max=float(np.max(abs(innovation))),
        conditional_cov=conditional_cov,
        innovation=innovation,
    )


def calculate(raw, hubble=HUBBLE, plumb=PLUMB):
    rows, cal, keep, covariance = source(raw)
    attachments, profiles, q = inputs(hubble, rows, cal)
    sys.path.insert(0, str(hubble / "research/stellar_residuals"))
    from catalogue import load  # Existing pinned host and field-corner reconstruction.

    original = load(raw, plumb)
    if original.indices != cal.tolist() or original.names != [
        r["host"] for r in attachments
    ]:
        raise ValueError("Fixed host reconstruction changed")
    output = []
    for arm, assignment in (("positional", np.arange(1701)), ("q00", q)):
        p = project(rows, cal, keep, covariance, assignment)
        check_projection(arm, p, plumb, hubble)
        prediction = fixed_shape(p["zbin"])
        for r in profiles:
            case = r["case"]
            mask = np.array(original.mask(case), float)
            if mask.sum() != int(r["shifted_curves"]):
                raise ValueError("Fixed host mask changed")
            step = 11.25 * math.log10(1 + float(r["x"]))
            fit = scores(p, mask, step, prediction)
            if arm == "positional":
                np.testing.assert_allclose(
                    fit["marginal"], float(r["fixed_chi2"]), atol=2e-6, rtol=0
                )
            output.append(
                dict(
                    arm=arm,
                    case=case,
                    step_mag=step,
                    scalar=fit["scalar"],
                    shape=fit["shape"],
                    compressed=fit["compressed"],
                    conditional=fit["conditional"],
                    full=fit["full"],
                    marginal=fit["marginal"],
                    marginal_profile=fit["marginal_profile"],
                )
            )
    for arm in ("positional", "q00"):
        reference = next(
            row["conditional"]
            for row in output
            if row["arm"] == arm and row["case"] == "uniform"
        )
        for row in output:
            if row["arm"] == arm:
                row["delta_conditional"] = row["conditional"] - reference
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "raw",
        type=Path,
        help="directory holding the two pinned Pantheon+ release files",
    )
    parser.add_argument("--out", type=Path, help="fresh CSV output path")
    parser.add_argument(
        "--source",
        type=Path,
        default=PLUMB,
        help="Plumb source checkout with the pinned standard library",
    )
    parser.add_argument(
        "--hubble",
        type=Path,
        default=HUBBLE,
        help="checkout with the reviewed fixed cases",
    )
    args = parser.parse_args()
    result = calculate(args.raw, args.hubble, args.source)
    fields = list(result[0])
    serialized = [
        {
            key: value if isinstance(value, str) else f"{value:.9f}"
            for key, value in row.items()
        }
        for row in result
    ]
    if args.out:
        with args.out.open("x", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(serialized)
    else:
        writer = csv.DictWriter(sys.stdout, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(serialized)


if __name__ == "__main__":
    main()
