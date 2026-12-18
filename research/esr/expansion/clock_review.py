"""Compare frozen histories with the published chronometer rows, without pooling."""

from concurrent.futures import ThreadPoolExecutor
import csv
from fractions import Fraction
import io
import json
import tempfile

import numpy as np

from audits import call, extra
from histories import menu
from monotone import forms
from observations import HERE, options, pinned, unique, write
from render import expansion, literal
from validation import PROBES

SOURCE = HERE / "coverage"
TABLE = "0f0a291c46fc94a95d425b0508e5c3b3824dbc67a660a73053e89e6182e6fad1"
ADD = "579af4669afdbbee259ab55dd7006d5bdee428745dabd8fec6320e5d7a72e976"
BASE = "https://arxiv.org/pdf/"
PINS = [
    (BASE, k, v)
    for k, v in [
        (
            "2110.04304v2",
            "c53662455a742232c199e6912c8011f0ba60e58e7d6a5371ce788de18ff475d3",
        ),
        (
            "2205.05701v3",
            "47cd542b883ec011401d8cda3349143b19b9612ef052b36bc110e2b460767fd9",
        ),
        (
            "2305.16387v1",
            "866ad06a94165458c17c777b09686cb738dab0fad8ab7621f8dbab994513b8de",
        ),
        (
            "2306.11425v1",
            "2f7b3b48e43c89e686325bb6e4809d8447cb3e18da877950bd33d0dcdaee0f2d",
        ),
        (
            "2506.03836v1",
            "503e87157060b1e6085b3286fb6e8d533e9874e18985551eac2be35d42dee2d6",
        ),
        (
            "2512.02109v1",
            "17938d122c34149b8722bfd0d7bce7cec5c43eb5a9a90a941bb67e80ff915049",
        ),
    ]
]
PARENTS = """zhang14 simon05 zhang14 desi_archive simon05 moresco12 moresco12 zhang14 simon05 zhang14
moresco12 moresco16 simon05 moresco16 moresco16 moresco16 desi_archive ratsimbazafy17 moresco16 stern10
moresco12 desi_archive moresco12 lega_training moresco12 lega_parent desi_archive moresco12 stern10 simon05
moresco12 vandels_parent simon05 moresco15 simon05 simon05 simon05 moresco15""".split()
ARCHIVE = (*PROBES, "p1_34", "constant")
HEADER = "model study_status compared systematics_limited conflict first worst_row max_widths at_three outside_one max_box_widths muse_stat_widths muse_box_widths hash"
POINTS = "model case z H effective_min_chi2 plumb_lo plumb_hi outcome"
LINKS = "tag reason detail body_sha256"


def numbers():
    t = np.loadtxt(
        io.BytesIO(pinned(SOURCE / "rates.csv", TABLE)), skiprows=1, delimiter=","
    )
    a = np.loadtxt(
        io.BytesIO(pinned(SOURCE / "additions.csv", ADD)), skiprows=1, delimiter=","
    )
    if t.shape != (38, 3) or a.shape != (4, 6):
        raise ValueError("rows")
    return t, a


def templates(t):
    origin = ["lega_training", "lega_parent", "vandels_parent"]
    text = """-- MNRAS 551, stag1607 Table 2. Point approximations only.
-- The grouped parent samples force exclusions. Membership across other
-- groups is not established. No use of a summed likelihood.
import links
"""
    for p in sorted(set(PARENTS) - set(origin)):
        text += f"inference {p}: cosmo.posterior_lineage {{\n}}\n"
    checks = ""
    for i, ((z, h, s), p) in enumerate(zip(t, PARENTS, strict=True), 1):
        name = f"r{i:02d}"
        text += f"""
role review.{name}: km/s/Mpc
inference table_{name}: review.{name} = {literal(h)} +- {literal(s)} km/s/Mpc {{
  assuming stat.table_width
  derived from {p}
  conditioned on age_rate requires regime.stellar_clock, regime.rate_transfer
}}
"""
        checks += f"  check {name}: table_{name} accept chi2 <= 9\n"
    text += (
        """
scope review_rates {
  allow regime.stellar_clock, regime.rate_transfer
"""
        + checks
        + """  check a: lick accept chi2 <= 9
  check b: spectra accept chi2 <= 9
  check c: photometry accept chi2 <= 9
  check d: salt_rate accept chi2 <= 9
  check e: vandels_rate accept chi2 <= 9
}
scope duplicate_sample {
  allow regime.stellar_clock, regime.rate_transfer
  check common_parent: lick, spectra accept chi2 <= 9
}
scope duplicate_training {
  allow regime.stellar_clock, regime.rate_transfer
  check common_training: lick, photometry accept chi2 <= 9
}
"""
    )
    curve = """import tables
import models
import std.math.quadrature (gauss_legendre_8)

theory review_curve {
  def h = 70
  def r(z) = 1
  def radial(z) = z
  def rate(z) = h / r(z) * (1 km/s/Mpc)
"""
    return {
        "tables.plumb": text,
        "history.plumb": curve + "}\n",
        "models.plumb": (HERE / "native/models.plumb").read_text(),
        "links.plumb": (SOURCE / "links.plumb").read_text(),
    }


def predictions():
    t, _ = numbers()
    curve = ""
    for i, (z, h, s) in enumerate(t, 1):
        curve += f"  predict review.r{i:02d} = rate({literal(z)}) assuming regime.stellar_clock, regime.rate_transfer\n"
    for tag, z in zip(
        ["lick", "spectra", "photometry", "salt", "vandels"],
        [0.75, 0.8, 0.75, 0.5, 1.26],
        strict=True,
    ):
        curve += f"  predict review.{tag} = rate({literal(z)}) assuming regime.stellar_clock, regime.rate_transfer\n"
    return curve


def all_points(out):
    models = {**menu(), **forms()}
    for folder, prefix in [("fits", "p"), ("roots", "b")]:
        with (out / folder / "des.csv").open() as f:
            for r in csv.DictReader(f):
                m = models.pop(r["model"])
                t = np.array(
                    [float(r["h"])]
                    + [float(r[prefix + str(j)]) for j in range(1, int(r["k"]))]
                )
                yield m, t
    if models:
        raise ValueError("incomplete table")


def render(m, t):
    extra = ""
    if m.label == "lcdm":
        extra = """audit parent: test_curve against duplicate_sample
audit training: test_curve against duplicate_training
"""
    return (
        f"""import history

theory test_curve extends review_curve {{
  override def h = {literal(t[0])}
{expansion(m, t)}{predictions()}}}
audit rowwise: test_curve against review_rates
"""
        + extra
    )


def examine(root, binary, case):
    receipt = root / "receipts" / case / "receipt.json"
    if not receipt.is_file():
        call(
            root,
            binary,
            "audit",
            "test.plumb",
            "--case",
            case,
            "--locked",
            "--offline",
            "--out",
            receipt.parent,
        )
    call(root, binary, "replay", receipt, "--target", "test.plumb", "--offline")
    doc = json.loads(receipt.read_bytes(), object_pairs_hook=unique)
    return doc["body"], doc["envelope"]["body_sha256"]


def process(root, binary, sources, t, a, model, theta, require=False):
    layers = {**sources, "test.plumb": render(model, theta)}
    if not (root / "plumb.lock").exists():
        if require:
            raise ValueError("missing archive")
        root.mkdir(exist_ok=True, parents=True)
        if any(root.iterdir()):
            raise ValueError("empty destination needed")
        for name, s in layers.items():
            (root / name).write_text(s)
        call(root, binary, "lock", ".")
    else:
        if any((root / name).read_text() != s for name, s in layers.items()):
            raise ValueError("stale Plumb source")
        call(root, binary, "lock", "--check", ".")
    if require and any(
        not (root / "receipts" / c / "receipt.json").exists()
        for c in (
            ["rowwise", "parent", "training"] if model.label == "lcdm" else ["rowwise"]
        )
    ):
        raise ValueError("missing receipt")
    body, digest = examine(root, binary, "rowwise")
    cases = [f"r{j:02d}" for j in range(1, 39)] + list("abcde")
    z = np.r_[t[:, 0], 0.75, 0.8, 0.75, 0.5, 1.26, 0.542]
    v = theta[0] / model.evaluate(z, theta)[0]
    h = np.r_[t[:, 1], t[23, 1], a[[3, 2, 0], 1], t[31, 1]]
    e = np.r_[t[:, 2], t[23, 2], a[[3, 2, 0], 2], t[31, 2]]
    shift = np.zeros((43, 2))
    shift[39:42] = a[[3, 2, 0], 4:6]
    box_centre = h + (shift[:, 1] - shift[:, 0]) / 2
    widths = (
        np.maximum(0, np.maximum(v[:-1] - h - shift[:, 1], h - v[:-1] - shift[:, 0]))
        / e
    )
    records = []
    for j, case in enumerate(cases):
        row = body["findings"][f"review_rates::{case}"]
        stat = row["disposition"]["outcome"]["outcome"]
        measures = row["measures"]
        if stat == "systematics_limited":
            lo, hi = 0.0, float(Fraction(measures["chi2_with_sys.hi"]))
        else:
            lo, hi = [float(Fraction(measures["chi2_min"][k])) for k in ("lo", "hi")]
        q = widths[j] ** 2
        expected = (
            "conflict"
            if q > 9
            else "systematics_limited"
            if abs(v[j] - box_centre[j]) > 3 * e[j]
            else "compared"
        )
        if not lo - 1e-6 <= q <= hi + 1e-6 or stat != expected:
            raise ValueError((model.label, case, q, lo, hi, stat))
        records.append([model.label, case, z[j], v[j], q, lo, hi, stat])
    joint = body["findings"].get("review_rates::global_joint", {})
    if not joint.get("measures", {}).get("joint.excluded"):
        raise ValueError(("expected exclusions", joint))
    reject = [r[1] for r in records if r[-1] == "conflict"]
    limited = sum(r[-1] == "systematics_limited" for r in records)
    raw = widths[:38]
    hi = int(v[-1] > a[1, 1])
    gap = abs(v[-1] - a[1, 1])
    muse = [gap / a[1, 2 + hi], max(0, gap - a[1, 4 + hi]) / a[1, 2 + hi]]
    summary = [
        model.label,
        body["audit_summary"]["status"],
        43 - len(reject) - limited,
        limited,
        len(reject),
        reject[0] if reject else "",
        cases[np.argmax(raw)],
        max(raw),
        sum(raw > 3),
        sum(raw > 1),
        max(widths[38:]),
        *muse,
        digest,
    ]
    links = []
    if model.label == "lcdm":
        for case in ("parent", "training"):
            b, d = examine(root, binary, case)
            (finding,) = b["findings"].values()
            result = finding["disposition"]
            if result["reason"] != "unknown_dataset_dependence":
                raise ValueError(result)
            links.append([case, result["reason"], result["detail"], d])
    return summary, records, links


def flags(p):
    extra(p)
    p.add_argument("--replay", action="store_true")
    p.add_argument("--selected", action="store_true")


def main():
    a = options(flags)
    if not a.scratch:
        raise ValueError("provide --scratch")
    t, extra_data = numbers()
    for host, name, digest in PINS:
        pinned(a.cache / name, digest)
    sources = templates(t)
    root = a.scratch.resolve()
    binary = a.binary.resolve()
    jobs = [
        (m, x) for m, x in all_points(a.out) if not a.selected or m.label in ARCHIVE
    ]

    def run(point):
        m, x = point
        return process(root / m.label, binary, sources, t, extra_data, m, x, a.replay)

    summaries, kept, overlaps = [], [], []
    with ThreadPoolExecutor(max_workers=a.jobs) as executor:
        for i, (summary, records, links) in enumerate(executor.map(run, jobs), 1):
            summaries.append(summary)
            if summary[0] in ARCHIVE:
                kept.extend(records)
            overlaps.extend(links)
            if i % 100 == 0:
                print(i, len(jobs), flush=True)

    def report(name, header, records):
        file = a.out / name
        if not a.replay:
            write(file, header, records)
            return
        with tempfile.TemporaryDirectory() as tmp:
            from pathlib import Path

            path = Path(tmp) / name
            write(path, header, records)
            if file.read_bytes() != path.read_bytes():
                raise ValueError(name)

    report("cc_selected.csv", POINTS, kept)
    report("cc_dependence.csv", LINKS, overlaps)
    if not a.selected:
        report("cc_review.csv", HEADER, summaries)
    elif a.replay:
        with (a.out / "cc_review.csv").open() as f:
            stored = [r for r in csv.DictReader(f) if r["model"] in ARCHIVE]
        if [r["hash"] for r in stored] != [s[-1] for s in summaries]:
            raise ValueError("changed selection")
    print("reviewed", len(summaries), "histories")


if __name__ == "__main__":
    main()
