# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Check the baseline marginal-budget exclusion with the full flat-T1 angle error."""

import argparse
import csv
import hashlib
import json
from pathlib import Path

from flint import arb, arb_mat, ctx

from certify_theta import MASS_TODAY


def matrix(rows):
    return arb_mat([[arb(str(x)) for x in row] for row in rows])


def column(values):
    return matrix([[x] for x in values])


def require(condition, message):
    if not condition:
        raise ValueError(message)


def positive_definite(rows):
    if any(x != y for row, col in zip(rows, zip(*rows, strict=True), strict=True)
           for x, y in zip(row, col, strict=True)):
        raise ValueError("asymmetric covariance")
    for n in range(1, len(rows) + 1):
        require(matrix([row[:n] for row in rows[:n]]).det() > 0, "unproved positive covariance")


def certify(data):
    def doc(name):
        return json.loads((data / name).read_text())

    def csv_rows(name):
        with (data / name).open() as stream:
            return list(csv.reader(stream))

    def means(name):
        return [arb(row["values"]["value"]) for row in doc(name)["rows"]]

    cmb = doc("early_cmb.cov.json")
    labels = ["thetastar", "ombh2", "ombch2"]
    require(cmb["labels"] == labels == [row["label"] for row in doc("early_cmb.table.json")["rows"]],
            "unexpected CMB axes")
    positive_definite(cmb["entries"])
    theta, baryons, matter = means("early_cmb.table.json")
    cov = matrix(cmb["entries"])
    slope = arb(".00299418")
    u = column(["1", ".03771543", "-.01060092"]) / slope
    centre = arb(".672512") + (theta - arb(".01041037")
        + arb(".03771543") * (baryons - arb(".02223208"))
        - arb(".01060092") * (matter - arb(".14207901"))) / slope
    h_max = centre + 3 * (u.transpose() * cov * u)[0, 0].sqrt() + arb(".0000215") / slope
    matter_max = matter + 3 * cov[2, 2].sqrt() + MASS_TODAY
    mb_min = means("pantheon_calibrator_mean.json")[0] - 3 * arb(csv_rows("pantheon_calibrator_cov.csv")[0][0]).sqrt()

    axis_bytes = (data / "pantheon_disjoint_axes.json").read_bytes()
    table = doc("pantheon_disjoint_means.json")
    require(table["axis_manifest_sha256"] == hashlib.sha256(axis_bytes).hexdigest(), "SN axes hash")
    axes = json.loads(axis_bytes)["items"]
    require(len(axes) == len(table["rows"]) == 20, "unexpected SN dimensions")
    sn_cov = csv_rows("pantheon_disjoint_cov.csv")
    cross, = csv_rows("pantheon_calibrator_shape_cross.csv")
    cal_var, = csv_rows("pantheon_calibrator_cov.csv")[0]
    # The marginal cuts use diagonal blocks of this one positive joint covariance.
    positive_definite([[cal_var, *cross], *[[v, *row] for v, row in zip(cross, sn_cov, strict=True)]])
    covariance = matrix(sn_cov)
    ones = column([1] * len(axes))
    weights = covariance.solve(ones)
    require(all(w > 0 for w in weights.entries()), "SN contrast has nonpositive weights")
    contrast = arb(0)
    for i, (axis, row) in enumerate(zip(axes, table["rows"], strict=True)):
        require(axis["id"] == row["label"] and axis["coordinate"].startswith("z="), "SN row mismatch")
        z = arb(axis["coordinate"][2:])
        require(0 < z and z <= arb("2.33"), "redshift outside the GL8 certificate")
        # At fixed physical matter density, H(z)^2 / H100^2 increases with h²
        # and with matter for z>=0. A right-endpoint sum bounds distance below.
        step = z / 1024
        distance = step * sum(1 / (h_max**2 + matter_max * ((1 + j * step)**3 - 1)).sqrt()
                              for j in range(1, 1025))
        # Include the certified flat GL8 error too, so either integral or rounded
        # quadrature satisfies the same lower bound. h>=0.6 in this scope.
        distance -= arb("2e-7") * z / arb(".6")
        dl = arb("2997.92458") * (1 + z) * distance
        model = mb_min + 25 + 5 * dl.log() / arb(10).log()
        contrast += weights[i, 0] * (model - arb(row["values"]["value"]))
    variance = (weights.transpose() * covariance * weights)[0, 0]
    require(contrast > 0 and variance > 0, "unproved one-sided SN contrast")
    floor = contrast**2 / variance
    if not floor > 40:
        raise ArithmeticError(f"SN budget exclusion unproved: {floor}")
    print("upper h bound", h_max, "lower SN chi² bound", floor, "budget 40")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, help="Plumb std/data directory with the joint calibration")
    ctx.prec = 112
    certify(parser.parse_args().data)
