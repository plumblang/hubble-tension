"""Pin the previously used rows and construct an exact SN-minus-tip certificate."""

import argparse
import csv
from fractions import Fraction
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile


HERE = Path(__file__).absolute().parent
RESEARCH = HERE.parents[2]
POPULATION = HERE.parents[1]
HOSTS = (
    "M101",
    "N1365",
    "N2442",
    "N3972",
    "N4038",
    "N4424",
    "N4536",
    "N4639",
    "N5643",
    "N7250",
)
RESPONDERS = {"N2442", "N4038", "N5643", "N7250"}
PINS = {
    "tips": "928841f293b9147671157c36ce258e82154ee8c519c18b91515fb672d13d7380",
    "pairs": "c1c106c7d5988dde365fbc0f81b2c61f009e686a6cf0673f959661e22b4faf57",
    "calibration": "5e6dfdb3895fef4b00c4187802c4a087b0928b1dbe9b924eefc3ed8d7f227a2a",
    "events": "7f13e307a77262c32bd9fcbb8792f227e706cce15e75763d8cdea498f363bb00",
    "injection": "43c1212af265a7e0894269821f81b9457648ba6966b21daaba577f2241bbb8d6",
    "curves": "3b2ae296d2e31e9850e689bb1afdc2d89d78a3705006156f9b799eacafbbc6c6",
    "pantheon": "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8",
}
SOURCES = {
    "tips": RESEARCH / "stellar_reductions/tip_fields.csv",
    "pairs": RESEARCH / "stellar_reductions/pairs.csv",
    "calibration": RESEARCH / "stellar_reductions/calibration_points.csv",
    "events": RESEARCH / "pantheon_screening/hosts.csv",
    "injection": POPULATION / "injection_hosts.csv",
    "curves": POPULATION / "crosswalk_curves.csv",
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def verify_bytes(key, data):
    if sha256(data) != PINS[key]:
        raise ValueError(f"different source bytes: {key}")
    return data


def read_source(key, path):
    return verify_bytes(key, path.read_bytes()).decode("utf-8")


def csv_rows(key, path):
    reader = csv.DictReader(io.StringIO(read_source(key, path)))
    if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
        raise ValueError(f"missing or repeated CSV column: {key}")
    rows = list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError(f"ragged CSV: {key}")
    return rows


def pantheon_rows(path):
    lines = read_source("pantheon", path).splitlines()
    columns = lines[0].split()
    if len(columns) != len(set(columns)):
        raise ValueError("repeated Pantheon+ column")
    rows = [dict(zip(columns, line.split(), strict=True)) for line in lines[1:]]
    calibrators = {i for i, row in enumerate(rows) if row["IS_CALIBRATOR"] == "1"}
    if len(rows) != 1701 or len(calibrators) != 77:
        raise ValueError("changed Pantheon+ calibrator table")
    return rows, calibrators


def extract(pp):
    tips = csv_rows("tips", SOURCES["tips"])
    pairs = csv_rows("pairs", SOURCES["pairs"])
    calibration = csv_rows("calibration", SOURCES["calibration"])
    injections = csv_rows("injection", SOURCES["injection"])
    events = csv_rows("events", SOURCES["events"])
    curves = csv_rows("curves", SOURCES["curves"])
    table, calibrators = pantheon_rows(pp / "Pantheon+SH0ES.dat")
    if len(tips) != 13 or tuple(r["field"] for r in tips[:10]) != HOSTS:
        raise ValueError("changed ten tip fields")
    if len(calibration) != 13 or tuple(r["field"] for r in calibration[:10]) != HOSTS:
        raise ValueError("changed plotted filter fields")
    if tuple(r["host"] for r in pairs) != HOSTS:
        raise ValueError("changed paired hosts")
    if any(
        a["LW"] != b["LW"] for a, b in zip(tips[:10], calibration[:10], strict=True)
    ):
        raise ValueError("different applied filter labels")
    active = {
        r["host"] for r in injections if r["host"] in HOSTS and r["active"] == "1"
    }
    if active != RESPONDERS:
        raise ValueError("changed responder mask")
    aliases = {"N0105": "N105A", "N0976": "N976A"}
    event_to_host = {r["event"]: aliases.get(r["host"], r["host"]) for r in events}
    if len(events) != len(event_to_host) or len(events) != 42:
        raise ValueError("changed R22 event mapping")
    if len(curves) != 77 or {int(r["table_index"]) for r in curves} != calibrators:
        raise ValueError("changed Pantheon+ crosswalk")
    event_aliases = {"2005df_ANU": "2005df", "2008fv_comb": "2008fv"}
    for r in curves:
        i = int(r["table_index"])
        event = event_aliases.get(table[i]["CID"], table[i]["CID"])
        if (
            r["cid"] != table[i]["CID"]
            or r["r22_event"] != event
            or r["host"] != event_to_host[event]
            or abs(float(r["ceph_dist_mag"]) - float(table[i]["CEPH_DIST"])) > 1e-9
        ):
            raise ValueError("changed curve attachment")
    curves = [r for r in curves if r["host"] in HOSTS]
    if len(curves) != 19:
        raise ValueError("changed ten-host curve count")
    for host, pair in zip(HOSTS, pairs, strict=True):
        found = {r["r22_event"] for r in curves if r["host"] == host}
        if found != set(pair["sn"].split("+")) or len(found) != (
            2 if host == "N5643" else 1
        ):
            raise ValueError(f"changed paired SN events: {host}")
        counts = {
            event: sum(r["r22_event"] == event and r["host"] == host for r in curves)
            for event in found
        }
        if len(set(counts.values())) != 1:
            raise ValueError(f"unequal curves per event: {host}")
    hosts_out = []
    for i, (host, tip, cal) in enumerate(
        zip(HOSTS, tips[:10], calibration[:10], strict=True), 1
    ):
        hosts_out.append(
            (
                host,
                str(i),
                tip["colour"],
                str(int(tip["LW"] == "F444W")),
                str(int(cal["plotted_LW"] == "F444W")),
                str(int(host in RESPONDERS)),
                tip["m115"],
                tip["s_tip"],
            )
        )
    curves_out = []
    for r in curves:
        host = r["host"]
        event = (
            11
            if (host, r["r22_event"]) == ("N5643", "2017cbv")
            else HOSTS.index(host) + 1
        )
        i = int(r["table_index"])
        curves_out.append(
            (
                f"c{i}",
                str(i),
                str(HOSTS.index(host) + 1),
                str(event),
                table[i]["m_b_corr"],
            )
        )
    return hosts_out, curves_out


def solve(matrix, target):
    n = len(target)
    a = [list(row) + [target[i]] for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            raise ValueError("rank-deficient five-column design")
        a[j], a[pivot] = a[pivot], a[j]
        scale = a[j][j]
        a[j] = [value / scale for value in a[j]]
        for i in range(n):
            if i != j:
                scale = a[i][j]
                a[i] = [x - scale * y for x, y in zip(a[i], a[j], strict=True)]
    return [row[-1] for row in a]


def weights(hosts):
    design = [
        [Fraction(1), Fraction(h[2]), Fraction(h[3]), Fraction(h[4]), Fraction(h[5])]
        for h in hosts
    ]
    variances = [Fraction(h[7]) ** 2 for h in hosts]
    gram = [
        [
            sum(
                (design[i][j] * design[i][k] / variances[i] for i in range(10)),
                Fraction(),
            )
            for k in range(5)
        ]
        for j in range(5)
    ]
    dual = solve(gram, [Fraction(0)] * 4 + [Fraction(1)])
    primal = [
        sum((design[i][j] * dual[j] for j in range(5)), Fraction()) / variances[i]
        for i in range(10)
    ]
    return primal, dual


def csv_text(header, rows):
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return out.getvalue()


def axis_text(name, ids):
    return (
        json.dumps(
            {
                "schema_version": "plumb.axis_manifest/v1",
                "id": name,
                "items": [
                    {
                        "id": item,
                        "role": f"contrast.{name[:-1]}",
                        "unit": "Dimensionless",
                        "coordinate": "",
                    }
                    for item in ids
                ],
            },
            separators=(",", ":"),
        )
        + "\n"
    )


def branch(name, values):
    lines = [f"def {name}(i) when 1 <= i and i <= {len(values)} ="]
    for i, value in enumerate(values, 1):
        lines.append(f"    if i == {i} then {value} else")
    lines.append("    1/0")
    return "\n".join(lines)


def module_text(primal, dual):
    producer = sha256(Path(__file__).read_bytes())

    def provenance(*keys):
        return f'  producer from "extract.py" sha256 "{producer}"\n' + "".join(
            f'  input "source/{key}" sha256 "{PINS[key]}"\n' for key in keys
        )

    return f"""-- Exact arithmetic on previously used Pantheon+ and JWST tip rows.
role contrast.host: Dimensionless
role contrast.curve: Dimensionless
assumption regime.fixed_rows: regime
  "Keep the ten paired hosts, 19 corrected curves, published three-decimal colours, and both filter assignments fixed."
assumption stat.independent_tips: statistical
  "For the tip-only floor, take the ten printed centroid errors as independent and omit all SN error and cross-covariance."
artifact host_axes: Axes from "data/hosts.json" rows 10
artifact curve_axes: Axes from "data/curves.json" rows 19
artifact hosts: CSV[Dimensionless,Dimensionless,Dimensionless,Dimensionless,Dimensionless,mag,mag]
  layout table labels "id" from "data/hosts.csv" axes host_axes rows 10
{provenance("tips", "calibration", "injection")}artifact curves: CSV[Dimensionless,Dimensionless,Dimensionless,mag]
  layout table labels "id" from "data/curves.csv" axes curve_axes rows 19
{provenance("pairs", "events", "curves", "pantheon")}
{branch("weight", primal)}
{branch("dual", dual)}

def curve_count(h) = sum(c in curves, if c["host"] == h then 1 else 0)
def event_count(e) = sum(c in curves, if c["event"] == e then 1 else 0)
def sn_mean(h) when 1 <= h and h <= 10 =
  sum(c in curves, if c["host"] == h then c["mb"] / curve_count(h) else 0 mag)
def apparent_contrast = sum(h in hosts, weight(h["index"])*(sn_mean(h["index"])-h["tip"]))
def tip_variance = sum(h in hosts, weight(h["index"])^2*h["sigma"]^2)

claim source_layout:
  sum(h in hosts, h["index"]) == 55 and
  sum(c in curves, 1) == 19 and
  curve_count(1) == 2 and curve_count(2) == 2 and
  curve_count(3) == 2 and curve_count(4) == 1 and
  curve_count(5) == 2 and curve_count(6) == 2 and
  curve_count(7) == 1 and curve_count(8) == 1 and
  curve_count(9) == 4 and curve_count(10) == 2 and
  event_count(9) == 2 and event_count(11) == 2
  assuming regime.fixed_rows
  expect conditional_result
  by exact_rational
claim masks:
  sum(h in hosts, h["response"]) == 4 and
  sum(h in hosts, if h["response"] == 0 or h["response"] == 1 then 1 else 0) == 10 and
  sum(h in hosts, if h["index"] == 3 or h["index"] == 5 or
      h["index"] == 9 or h["index"] == 10 then h["response"] else 0) == 4 and
  sum(h in hosts, h["actual"]) == 3 and
  sum(h in hosts, if h["actual"] == 0 or h["actual"] == 1 then 1 else 0) == 10 and
  sum(h in hosts, if h["index"] == 1 or h["index"] == 7 or
      h["index"] == 10 then h["actual"] else 0) == 3 and
  sum(h in hosts, h["plotted"]) == 3 and
  sum(h in hosts, if h["plotted"] == 0 or h["plotted"] == 1 then 1 else 0) == 10 and
  sum(h in hosts, if h["index"] == 1 or h["index"] == 8 or
      h["index"] == 10 then h["plotted"] else 0) == 3
  assuming regime.fixed_rows
  expect conditional_result
  by exact_rational
claim nuisance_moments:
  sum(h in hosts, weight(h["index"])) == 0 and
  sum(h in hosts, weight(h["index"])*h["colour"]) == 0 and
  sum(h in hosts, weight(h["index"])*h["actual"]) == 0 and
  sum(h in hosts, weight(h["index"])*h["plotted"]) == 0 and
  sum(h in hosts, weight(h["index"])*h["response"]) == 1
  assuming regime.fixed_rows
  expect conditional_result
  by exact_rational
claim minimum_variance_kkt:
  sum(h in hosts, if h["sigma"]^2*weight(h["index"])/(1 mag)^2 ==
      dual(1)+dual(2)*h["colour"]+dual(3)*h["actual"]+
      dual(4)*h["plotted"]+dual(5)*h["response"] then 1 else 0) == 10 and
  sum(h in hosts, if h["sigma"] > 0 mag then 1 else 0) == 10 and
  tip_variance/(1 mag)^2 == dual(5)
  assuming regime.fixed_rows
  expect conditional_result
  by exact_rational
claim signed_apparent_value:
  apparent_contrast > 0.02947478984 mag and
  apparent_contrast < 0.02947478985 mag and
  -sum(h in hosts, weight(h["index"])*h["response"])*(1 mag) == -1 mag
  assuming regime.fixed_rows
  expect conditional_result
  by exact_rational
claim optimistic_tip_floor:
  tip_variance > (0.03447383 mag)^2 and
  tip_variance < (0.03447385 mag)^2
  assuming regime.fixed_rows, stat.independent_tips
  expect conditional_result
  by exact_rational
claim too_small_tip_variance:
  tip_variance <= (0.03 mag)^2
  assuming regime.fixed_rows, stat.independent_tips
  expect conflict exact_witness
  by exact_rational
claim missing_host_refusal:
  sn_mean(11) > 0 mag
  expect blocked domain_violation
  by exact_rational
"""


def formatted_module(primal, dual, plumb):
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "contrast.plumb"
        path.write_text(module_text(primal, dual))
        subprocess.run([plumb, "--offline", "fmt", path], check=True)
        return path.read_text()


def render(pp, plumb=None):
    plumb = plumb or os.environ.get("PLUMB_BIN", "plumb")
    hosts, curves = extract(pp)
    primal, dual = weights(hosts)
    files = {
        "data/hosts.csv": csv_text(
            ("id", "index", "colour", "actual", "plotted", "response", "tip", "sigma"),
            hosts,
        ),
        "data/curves.csv": csv_text(("id", "index", "host", "event", "mb"), curves),
        "data/hosts.json": axis_text("hosts", [h[0] for h in hosts]),
        "data/curves.json": axis_text("curves", [c[0] for c in curves]),
        "contrast.plumb": formatted_module(primal, dual, plumb),
    }
    return files, primal, dual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="compare every generated byte with the locked source",
    )
    parser.add_argument(
        "--pp",
        type=Path,
        default=Path(os.environ["PP_INPUTS"]) if "PP_INPUTS" in os.environ else None,
    )
    args = parser.parse_args()
    if args.pp is None:
        parser.error("pass --pp or set PP_INPUTS")
    files, primal, dual = render(args.pp)
    for name, value in files.items():
        path = HERE / name
        if args.check:
            if not path.exists() or path.read_bytes() != value.encode():
                raise ValueError(f"generated bytes differ: {name}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(value)
    hosts, curves = extract(args.pp)
    means = [
        sum((Fraction(c[4]) for c in curves if int(c[2]) == i), Fraction())
        / sum(int(c[2]) == i for c in curves)
        for i in range(1, 11)
    ]
    contrast = sum(
        (primal[i] * (means[i] - Fraction(hosts[i][6])) for i in range(10)), Fraction()
    )
    variance = dual[4]
    print(
        f"source_hashes=7 curves=19 hosts=10 contrast_mag={float(contrast):.12f} "
        f"tip_sigma_mag={float(variance ** Fraction(1, 2)):.12f}"
    )


if __name__ == "__main__":
    main()
