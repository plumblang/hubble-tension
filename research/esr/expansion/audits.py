"""Recompile frozen curves, check Plumb's per-block results, then replay offline."""

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

import numpy as np

from fitting import MAG
from observations import C, options, write, unique
from render import SOURCE, render
from search import Study, PANELS, choices
from validation import results, PROBES

MODULES = ("panel.plumb", "models.plumb", "bridge.plumb")
HEADER = "tag model status clock_chi2 shape_chi2 geometry_chi2 lens_B1608 lens_HE0435 max_score_diff compared_shape_full first_conflict body_sha256"


def call(root, bin, *args):
    p = subprocess.run([bin, *map(str, args)], cwd=root, text=True, capture_output=True)
    if p.returncode:
        raise RuntimeError((root, args, p.stdout[:800], p.stderr[:1200]))
    return p.stdout


def value(measures):
    for key in ["chi2", "chi2.hi", "chi2_min"]:
        if key in measures:
            v = measures[key]
            return float(Fraction(v["hi"] if isinstance(v, dict) else v))
    raise ValueError(list(measures))


def compare_bins(sn, r):
    _, distance = r.model.evaluate(sn.z, r.theta)
    y = (
        r.intercept
        + MAG * np.log((1 + sn.z) * distance)
        + r.offset * (sn.role == "sn.dovekie_legacy_modulus")
    )
    return np.linalg.norm(sn.W @ (y - sn.y)) ** 2


@dataclass
class Point:
    tag: str
    group: str
    result: object
    scope: str
    expected: dict
    content: str

    def check(self, path):
        doc = json.loads(path.read_text(), object_pairs_hook=unique)
        body = doc["body"]
        status = body["audit_summary"]["status"]
        values = []
        diffs = []
        conflicts = []
        missing = []
        for key in ["clocks", "sn", "geometry", "b1608", "he0435"]:
            finding = body["findings"].get(self.scope + "::" + key)
            if not finding:
                if key in self.expected:
                    raise ValueError((self.tag, key))
                values.append("")
                continue
            if finding["disposition"]["disposition"] != "evaluated":
                missing.append(key)
                values.append("")
                continue
            measure = value(finding["measures"])
            values.append(measure)
            if key in self.expected:
                diffs.append(abs(measure - self.expected[key]))
            outcome = finding["disposition"]["outcome"]["outcome"]
            if outcome == "conflict":
                conflicts.append(key)
            elif outcome != "compared":
                raise ValueError((self.tag, outcome))
        diff = max(diffs, default=0)
        if diff > 1e-5:
            raise ValueError((self.tag, "parity", diff, self.expected, values))
        if self.group == "missing":
            if status != "incomplete" or missing != ["geometry"]:
                raise ValueError((self.tag, status, missing))
        elif missing or status != ("contradicted" if conflicts else "consistent"):
            raise ValueError((self.tag, status, conflicts, missing))
        return [
            self.tag,
            self.result.model.label,
            status,
            *values,
            diff,
            self.result.sn,
            conflicts[0] if conflicts else "",
            doc["envelope"]["body_sha256"],
        ]


LENSES = {
    "b1608": (0.6304, 1.394, 4000, 7.0531, 0.22824),
    "he0435": (0.4546, 1.693, 653.9, 7.5793, 0.10312),
}


def lens_distances(r):
    for name, (zl, zs, shift, mu, sigma) in LENSES.items():
        il, iso = r.model.evaluate([zl, zs], r.theta)[1]
        d = C / r.theta[0] * il * iso / (iso - il)
        if d <= shift:
            raise ValueError("outside lens likelihood support")
        yield name, d, ((np.log(d - shift) - mu + sigma**2) / sigma) ** 2


def cases(study, all_des):
    for name in ["des"] if all_des else ["des", "des_step", "pp"]:
        panel = study.panel(PANELS[name])
        scope = "des_geometry" if name != "pp" else "pp_geometry"
        sn = study.lib.block("dovekie_split" if name != "pp" else "pantheon_disjoint")
        fits = {r.model.label: r for r in results(study.args.out, name, panel)}
        keep = (
            set(PROBES)
            | {"constant", "coast"}
            | {r.model.label for r in choices(fits).values()}
        )
        for key, r in fits.items():
            if not all_des and key not in keep:
                continue
            tag = name + "_" + key
            expected = {
                "clocks": r.clocks,
                "sn": compare_bins(sn, r),
                "geometry": r.bao,
            }
            yield Point(
                tag, name, r, scope, expected, render(tag, r, scope, name == "des_step")
            )
            if not all_des and name == "des":
                if key == "lcdm":
                    yield Point(
                        "missing",
                        "missing",
                        r,
                        scope,
                        {"clocks": r.clocks, "sn": expected["sn"]},
                        render("missing", r, scope, template=False),
                    )
                if key in PROBES:
                    tag = "lens_" + key
                    yield Point(
                        tag,
                        "lens",
                        r,
                        "lenses",
                        {label: chi for label, _, chi in lens_distances(r)},
                        render(tag, r, "lenses"),
                    )


def generate_files(folder, points):
    folder.mkdir(exist_ok=True, parents=True)
    for key in MODULES:
        if folder != SOURCE:
            shutil.copyfile(SOURCE / key, folder / key)
    (folder / "points.plumb").write_text(
        "import bridge\n\n" + "\n".join(p.content for p in points)
    )


def check_point(root, bin, p, make):
    out = root / "receipts" / p.tag
    if make and not (out / "receipt.json").exists():
        call(
            root,
            bin,
            "audit",
            "points.plumb",
            "--case",
            p.tag,
            "--offline",
            "--locked",
            "--out",
            out,
        )
    file = out / "receipt.json"
    call(root, bin, "replay", file, "--target", "points.plumb", "--offline")
    return p.check(file)


def batch(study, points=None, output="menu_audits.csv"):
    args = study.args
    if not args.scratch:
        raise ValueError("give a separate scratch directory")
    base = args.scratch.resolve()
    if points is None:
        points = list(cases(study, True))

    def audit(point):
        root = base / point.tag
        if (root / "plumb.lock").exists():
            if (
                root / "points.plumb"
            ).read_text() != "import bridge\n\n" + point.content or any(
                (root / k).read_bytes() != (SOURCE / k).read_bytes() for k in MODULES
            ):
                raise ValueError("changed input, start a fresh scratch directory")
            call(root, args.binary, "lock", "--check", ".")
        else:
            generate_files(root, [point])
            call(root, args.binary, "lock", ".")
        return check_point(root, args.binary, point, True)

    rows = []
    with ThreadPoolExecutor(max_workers=args.jobs) as workers:
        for i, row in enumerate(workers.map(audit, points)):
            rows.append(row)
            if (i + 1) % 50 == 0:
                print(i + 1, len(points), flush=True)
    write(args.out / output, HEADER, rows)
    print(
        "checked",
        len(rows),
        "compiler",
        hashlib.sha256(args.binary.read_bytes()).hexdigest(),
    )


def extra(p):
    p.add_argument("--binary", type=Path, required=True)
    p.add_argument("--scratch", type=Path)
    p.add_argument("--jobs", type=int, default=3)


if __name__ == "__main__":
    args = options(extra)
    args.binary = args.binary.resolve()
    batch(Study(args))
