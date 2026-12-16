"""Reproject both marginal GLS estimates and their signed covariance."""

import csv
import hashlib
import io
import json
import shutil
from decimal import Decimal
from fractions import Fraction

import numpy as np
from scipy.linalg import cho_factor, cho_solve, cholesky, solve_triangular


ORDER_PIN = "64bc920e6ac046e6392e806a1828224df06612f1f940ba2f7e89546283e06cf8"
ARMS = ("positional", "mapped", "mapped_fixed_z")
SHAPE_COV = "pantheon_disjoint_cov.csv"
MAPPED_COV_PIN = "57f576a6c332b1834822307424b9d2225ffb3a66820f47d5746b50eb625e392e"


def read_order(path, rows):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != ORDER_PIN:
        raise ValueError("Unexpected candidate order SHA-256")
    return parse_order(raw, [Decimal(r["zHD"]) for r in rows])


def parse_order(raw, z):
    header, *pairs = csv.reader(io.StringIO(raw.decode("ascii")), strict=True)
    if header != ["table_index", "covariance_index"]:
        raise ValueError("Unexpected candidate order columns")
    q = []
    for i, (table, covariance) in enumerate(pairs):
        if table != str(i) or not covariance.isdecimal():
            raise ValueError("Expected one zero-based, ordered pair per table row")
        q.append(int(covariance))
    if sorted(q) != list(range(len(z))):
        raise ValueError("Order must be a complete permutation")
    if any(z[i] != z[j] for i, j in enumerate(q)):
        raise ValueError("Candidate moves rows between zHD groups")
    return np.array(q)


def reassign(cov, q):
    # q maps table row to covariance row, including rows later excised.
    return cov[np.ix_(q, q)]


def check_assignment(original, assigned, q, cal, keep):
    """Check source indices before compression, including the signed rectangular block."""
    inverse = np.argsort(q)
    if not np.array_equal(q[inverse], np.arange(len(original))):
        raise ValueError("Non-bijective covariance assignment")
    cross = assigned[cal][:, keep]
    for row, source in zip(cross, q[cal], strict=True):
        if not np.array_equal(row, original[source, q[keep]]):
            raise ValueError("Different signed calibrator to shape cell")
    if not np.array_equal(assigned[inverse][:, inverse], original):
        raise ValueError("Different covariance after undoing both axes")
    print("Signed cross cells", cross.size, "negative", (cross < 0).sum(),
          "zero", (cross == 0).sum(), "positive", (cross > 0).sum())


def verify_covariance(path, computed):
    stored = np.loadtxt(path, delimiter=",")
    np.testing.assert_allclose(stored, computed, atol=1e-15, rtol=1e-12)
    print("Maximum shape covariance difference (mag^2)", np.max(np.abs(stored - computed)))


def joint_projection(cov, cal, keep, design, shape_cov):
    """Match scripts/r22_dependence.py and check by lifting back to all rows."""
    cc = cov[np.ix_(cal, cal)]
    ss = cov[np.ix_(keep, keep)]
    weights = cho_solve(cho_factor(cc), np.ones(cal.sum()))
    weights /= weights.sum()
    inv_design = cho_solve(cho_factor(ss), design)
    cross = weights @ cov[np.ix_(cal, keep)] @ inv_design @ shape_cov
    joint = np.block([[np.array([[weights @ cc @ weights]]), cross[None, :]],
                      [cross[:, None], shape_cov]])
    op = np.zeros((len(joint), len(cov)))
    op[0, cal] = weights
    op[1:, keep] = shape_cov @ inv_design.T
    np.testing.assert_allclose(op @ cov @ op.T, joint, atol=1e-16, rtol=1e-11)
    np.testing.assert_allclose(op[1:, keep] @ design, np.eye(len(shape_cov)), atol=1e-12, rtol=0)
    cholesky(joint)
    return weights, joint


def native_check(work, out, std, data, nominal, hoyt, cal, keep, cov, design, zbin, run):
    """Stage an equivalent direct-coordinate fit for the pinned compiler."""
    import prepare
    import sn_staging as stage
    from sn_verify import check_factor
    from triage import read_json
    from verify import projector

    work.mkdir()
    dest = work / "data"
    dest.mkdir()
    # The archived template shifts after fitting. The direct template already
    # puts the 20 mag on the input side and has the signed output coordinates.
    template = (prepare.ROOT / "pantheon.plumb").read_text()
    if template.count("] + 20 mag") == 40:
        template = template.replace("] + 20 mag", "]")
    elif template.count('= q["pp_disjoint_') != 40 or "] + 20 mag" in template:
        raise ValueError("Unexpected native shape emission template")
    (work / "pantheon.plumb").write_text(template)
    caxes = read_json(data / "pantheon_calibrator_axes.json")["items"]
    saxes = read_json(data / "pantheon_disjoint_axes.json")["items"]
    stage.check_bin_redshifts(saxes, zbin)
    for tag, items in (("shape", saxes), ("cal", caxes), ("joint", caxes + saxes)):
        doc = dict(schema_version="plumb.axis_manifest/v1", id=f"{tag}_bins", items=items)
        (dest / f"{tag}_bins.json").write_text(json.dumps(doc) + "\n")

    z = np.array([float(r["zHD"]) for r in nominal])[keep]
    hel = np.array([float(r["zHEL"]) for r in nominal])[keep]
    baseline = stage.reference_modulus(z, hel) - design @ stage.reference_modulus(zbin, zbin)
    response = {"calibrator": np.array([
        float(Decimal(r["m_b_corr"]) - Decimal(r["CEPH_DIST"]) + 19)
        for r, selected in zip(nominal, cal, strict=True) if selected
    ])}
    stage.write_image(dest, "cal", response["calibrator"])
    for tag, rows in (("nominal", nominal), ("hoyt", hoyt)):
        response[tag] = np.array([float(r["m_b_corr"]) for r in rows])[keep] - baseline
        stage.write_image(dest, tag, response[tag])
    for tag, mask, x in (("cal", cal, np.ones((cal.sum(), 1))), ("shape", keep, design)):
        ids = [f"pp_{i:04d}" for i in np.flatnonzero(mask)]
        stage.axis(dest / f"{tag}_rows.json", ids, ["pp_replay.equation"] * len(ids))
        stage.write_image(dest, f"{tag}_design", x.T)
        stage.write_image(dest, f"{tag}_cov", cov[np.ix_(mask, mask)])
    stage.write_image(dest, "joint_design", np.vstack([np.zeros(keep.sum()), design.T]))
    run(work, "lock", ".", "--std", std)
    run(work, "lock", "--check", ".", "--std", std)
    native = run(work, "check", "pantheon.plumb", "--locked", "--std", std, out=out / "fit")["body"]
    expected = {"calibrator", "nominal", "hoyt", "refused_independent_calibrator"}
    if native["expectations"] != dict.fromkeys(expected, True):
        raise ValueError("Failed native marginal fit or independence refusal")

    losses = {}
    estimators = {}
    for name, mask, x, offset, stem, column in (
        ("calibrator", cal, np.ones((cal.sum(), 1)), -19, "calibrator", "value"),
        ("nominal", keep, design, 0, "disjoint", "value"),
        ("hoyt", keep, design, 0, "disjoint", "hoyt_value"),
    ):
        lower, white_x, white_op = projector(cov[np.ix_(mask, mask)], x)
        white_y = solve_triangular(lower, response[name], lower=True)
        theta = white_op @ white_y
        residual = white_y - white_x @ theta
        losses[name] = float(residual @ residual)
        estimators[name] = solve_triangular(lower.T, white_op.T, lower=False).T
        suffix = "mean" if name == "calibrator" else "means"
        means = read_json(data / f"pantheon_{stem}_{suffix}.json")["rows"]
        with (data / f"pantheon_{stem}_cov.csv").open() as stream:
            cells = [[Fraction(x) for x in row] for row in csv.reader(stream)]
        factor = native["emitted"][name]
        if [a["id"] for a in factor["axes"]] != [row["label"] for row in means]:
            raise ValueError("Emitted fit labels differ from the campaign")
        published = [Fraction(r["values"][column]) for r in means]
        covariance = white_op @ white_op.T
        np.testing.assert_allclose(theta + offset, np.array(published, float), rtol=0, atol=5.02e-11)
        np.testing.assert_allclose(covariance, np.array(cells, float), rtol=6e-11, atol=2e-16)
        check_factor(factor, theta + offset, covariance, losses[name],
                     len(white_y) - len(theta), widths=(1e-5, 1e-7, 1e-3),
                     published_mean=published, published_cov=cells)

    published = np.loadtxt(data / "pantheon_calibrator_shape_cross.csv", delimiter=",", ndmin=2)
    for name in ("nominal", "hoyt"):
        cross = estimators["calibrator"] @ cov[np.ix_(cal, keep)] @ estimators[name].T
        np.testing.assert_allclose(cross, published, atol=2e-15, rtol=6e-11)
    return losses


def project(work, out, original, source, arm, q, run, *, reference_cov=None, replay=False):
    import prepare
    import project_pantheon as pp
    from r22_dependence import export_calibration
    from sn_staging import design_for
    from triage import read_json

    nominal, hoyt, released, cal, keep = source
    if arm not in ARMS:
        raise ValueError(f"Unknown arm: {arm}")
    order = np.arange(len(q)) if arm == "positional" else q
    moved = order != np.arange(len(q))
    cov = reassign(released, order)
    check_assignment(released, cov, order, cal, keep)
    cholesky(cov)
    z, hel, mb = (np.array([float(r[key]) for r in nominal])[keep]
                  for key in ("zHD", "zHEL", "m_b_corr"))
    corrected = np.array([float(r["m_b_corr"]) for r in hoyt])[keep]
    design = design_for(z, prepare.EDGES, range(20))
    if pp.BIN_EDGES != prepare.EDGES:
        raise ValueError("Bin edges disagree across reductions")
    ss = cov[np.ix_(keep, keep)]
    zb, m, mh, cb, _, counts, loss, loss_h = pp.compress_subset(z, hel, mb, corrected, ss)
    if arm == "mapped_fixed_z":
        # Hold the original unrounded reference redshifts and rebase both means.
        w = 1 / released.diagonal()[keep]
        fixed = np.array([np.sum(z[col] * w[col]) / np.sum(w[col]) for col in design.T.astype(bool)])
        shift = pp.mu_model(fixed, fixed, 0.3, -1, 0) - pp.mu_model(zb, zb, 0.3, -1, 0)
        zb, m, mh = fixed, m + shift, mh + shift

    weights, joint = joint_projection(cov, cal, keep, design, cb)
    cal_y = [float(r["m_b_corr"]) - float(r["CEPH_DIST"])
             for r, selected in zip(nominal, cal, strict=True) if selected]
    mean = float(weights @ cal_y)
    derived = work / "projection"
    derived.mkdir()
    pp.export_artifacts(derived, zb, m, mh, cb)
    export_calibration(derived, mean, joint)
    if arm == "positional":
        std = original
        # The last digits of the shape covariance depend on the BLAS. Replay
        # with the exact archived bytes after the study's numerical check.
        for file in derived.iterdir():
            ref = std / "data" / file.name
            if file.name == SHAPE_COV:
                verify_covariance(ref, cb)
            elif file.read_bytes() != ref.read_bytes():
                raise ValueError(f"Positional projection differs from std: {file.name}")
    else:
        std = work / "std"
        shutil.copytree(original, std, ignore=shutil.ignore_patterns(*(f.name for f in derived.iterdir())))
        for file in derived.iterdir():
            source_file = file
            if file.name == SHAPE_COV and reference_cov is not None:
                if hashlib.sha256(reference_cov.read_bytes()).hexdigest() != MAPPED_COV_PIN:
                    raise ValueError("Unexpected mapped covariance digest")
                verify_covariance(reference_cov, cb)
                source_file = reference_cov
            shutil.copyfile(source_file, std / "data" / file.name)
        run(work, "lock", "std")
        before, after = [read_json(d / "lock.json") for d in (original, std)]
        expected = {"data/" + f.name for f in derived.iterdir()
                    if f.read_bytes() != (original / "data" / f.name).read_bytes()}
        for name in expected:
            before["artifacts"][name] = after["artifacts"][name]
        if before != after:
            raise ValueError("An unrelated standard library input changed")
    run(work, "lock", "--check", std)
    data = std / "data"
    # Keep the actual audit inputs, including the archived positional covariance.
    saved = out / "projection"
    if replay:
        if {f.name for f in saved.iterdir()} != {f.name for f in derived.iterdir()}:
            raise ValueError("Different projection file set")
        for file in derived.iterdir():
            if (saved / file.name).read_bytes() != (data / file.name).read_bytes():
                raise ValueError(f"Recomputed projection changed: {file.name}")
    else:
        saved.mkdir()
        for file in derived.iterdir():
            shutil.copyfile(data / file.name, saved / file.name)
    var = np.loadtxt(data / "pantheon_calibrator_cov.csv", ndmin=2)
    cross = np.loadtxt(data / "pantheon_calibrator_shape_cross.csv", delimiter=",", ndmin=2)
    shape = np.loadtxt(data / SHAPE_COV, delimiter=",")
    cholesky(np.block([[var, cross], [cross.T, shape]]))
    losses = native_check(work / "fit", out, std, data, nominal, hoyt, cal, keep, cov,
                          design, zb, run)
    np.testing.assert_allclose([losses["nominal"], losses["hoyt"]], [loss, loss_h],
                               rtol=0, atol=2e-9)
    common = np.linalg.solve(cb, np.ones(len(cb)))
    common /= common.sum()
    stats = dict(arm=arm, moved=moved.sum(), moved_calibrator=(moved & cal).sum(),
                 moved_retained=(moved & keep).sum(), from_outside_calibrator=(cal & ~cal[order]).sum(),
                 from_outside_retained=(keep & ~keep[order]).sum(),
                 calibrator_mag=f"{mean:.10f}", sigma_mag=f"{np.sqrt(joint[0, 0]):.10f}",
                 offset_cross_mag2=f"{joint[0, 1:] @ common:.10e}",
                 **{f"{k}_chi2_min": f"{v:.8f}" for k, v in losses.items()})
    bins = [dict(arm=arm, label=f"pp_disjoint_{i+1:02d}", rows=counts[i], z=f"{zb[i]:.8f}",
                 mag=f"{m[i]:.10f}", hoyt_mag=f"{mh[i]:.10f}",
                 sigma_mag=f"{np.sqrt(cb[i, i]):.10f}", cross_mag2=f"{joint[0, i+1]:.10e}")
            for i in range(len(zb))]
    return std, stats, bins
