"""Link projected quantities in the Plumb module to direct calculations on release rows."""

import csv
import io
import json

import numpy as np

from release import GAIN, HERE
from direct import cap_axis, check


def axes(labels, name):
    items = [
        dict(id=label, role=f"projection.{name}", unit="Dimensionless", coordinate="")
        for label in labels
    ]
    return (
        json.dumps(
            dict(schema_version="plumb.axis_manifest/v1", id=name, items=items),
            separators=(",", ":"),
        )
        + "\n"
    )


def table(labels, columns):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["id", *columns])
    for row in zip(labels, *columns.values(), strict=True):
        writer.writerow([row[0], *(f"{x:.12f}" if x else "0" for x in row[1:])])
    return output.getvalue()


def projections(data, f, cal, z):
    # Every response column refers to the same stellar pattern per unit gain.
    w = cal.weights
    restricted = cap_axis(f, (data.table6[:, 1] + 0.0005) ** 2)
    positive = 0.95 * np.minimum(
        restricted, (f.matched @ data.pattern) * GAIN / f.length
    )
    return dict(
        weight=w,
        distance=data.distances,
        center=f.matched @ data.pattern,
        direction=z["axis"],
        variance=f.covariance.diagonal(),
        sd=data.table6[:, 1],
        capped=restricted,
        positive=positive,
    )


def check_input(data, f, cal, z):
    expected = projections(data, f, cal, z)
    directory = HERE / "data"
    labels = axes(data.hosts, "host")
    if (directory / "hosts.json").read_text() != labels:
        raise ValueError("different host axis")
    with (directory / "weights.csv").open(newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != ["id", *expected]:
            raise ValueError("different response columns")
        for host, row, i in zip(data.hosts, rows, range(37), strict=True):
            if row.pop("id") != host:
                raise ValueError("different host key")
            for key, values in expected.items():
                check(key, float(row[key]), values[i], 5.1e-12)
    check("injection residual length per gain", f.length / GAIN, 14.157354990426, 1e-11)
    check(
        "central distance variance",
        cal.weights @ f.covariance @ cal.weights,
        0.000560672694674,
        1e-15,
    )
