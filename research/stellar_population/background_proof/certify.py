"""Check the concrete finite-step exclusion on the current standard library."""

import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess

from flint import ctx

from instantiate import concrete
import point as pt

FORMAL = "d99d7a90ba5ea14d8565d390b644d3147506695e2954d06914b79cdb5dccefe5"
AXIOMS = "[propext, Classical.choice, Quot.sound]"
MODULES = (
    "Change",
    "Score",
    "Shape",
    "Ellipse",
    "Acoustic",
    "Bound",
    "Distance",
    "Positional",
    "Mapped",
)


def run(path, *cmd, env=None):
    proc = subprocess.run(
        cmd, cwd=path, text=True, capture_output=True, timeout=300, env=env
    )
    if proc.returncode:
        raise ValueError(f"{cmd}: {proc.stdout[-1200:]} {proc.stderr[-1200:]}")
    return proc.stdout


def formal(lake, out, inputs):
    directory = pt.HERE / "formal"
    files = sorted(
        p for p in directory.rglob("*") if p.is_file() and ".lake" not in p.parts
    )
    packed = b"".join(
        str(p.relative_to(pt.HERE)).encode()
        + b"\0"
        + hashlib.sha256(p.read_bytes()).digest()
        for p in files
    )
    pt.require(hashlib.sha256(packed).hexdigest() == FORMAL, "different Lean argument")
    for name in ("lakefile.toml", "lean-toolchain", "lake-manifest.json"):
        pt.require(
            (directory / name).read_bytes() == (lake / name).read_bytes(),
            f"changed {name}",
        )
    prefix = Path(run(lake, "lean", "--print-prefix").strip())
    compiler = prefix / "bin/lean"
    pt.require("version 4.30.0" in run(lake, compiler, "--version"), "wrong Lean")
    modules = (
        run(lake, "lake", "env", "printenv", "LEAN_PATH").strip().split(os.pathsep)
    )
    # The proof itself is rebuilt from empty output. Import only dependency objects.
    modules = [d for d in modules if ".lake/packages/" in d]
    pt.require(any("/mathlib/" in d for d in modules), "missing Mathlib environment")
    env = {
        **os.environ,
        "LEAN_PATH": os.pathsep.join([str(out), *modules]),
        "LEAN_NUM_THREADS": "1",
    }
    out.mkdir()
    for file in files:
        if file.suffix == ".lean":
            new = out / file.relative_to(directory)
            new.parent.mkdir(exist_ok=True)
            shutil.copyfile(file, new)
    names = ["Support/" + m for m in MODULES] + ["Support"]
    for s in inputs:
        name = s.tag.capitalize() + "Inputs"
        (out / (name + ".lean")).write_text(concrete(s))
        names.append(name)
    for name in names:
        output = run(
            out,
            compiler,
            "-j1",
            "-DwarningAsError=true",
            "-o",
            name + ".olean",
            name + ".lean",
            env=env,
        )
        if name.endswith("Inputs"):
            expected = f"'{name}.bound' depends on axioms: {AXIOMS}"
            pt.require(output.strip() == expected, "unexpected proof dependencies")
            print(output.strip())
        if name == "Support":
            expected = [
                f"'Support.{n}' depends on axioms: {AXIOMS}"
                for n in ("units", "positional", "mapped")
            ]
            pt.require(
                output.splitlines() == expected, "unexpected theorem dependencies"
            )
    print("Rebuilt", len(names), "Lean files from source")


def limits(cli, std, out):
    pt.pin(pt.HERE, pt.LIMITS, "plumb.lock")
    tool = (cli, "--offline")
    run(pt.HERE, *tool, "lock", "--check", ".", "--std", std)
    run(
        pt.HERE,
        *tool,
        "check",
        "limits.plumb",
        "--std",
        std,
        "--locked",
        "--no-cache",
        "--out",
        out,
    )
    run(pt.HERE, *tool, "replay", out, "--target", "limits.plumb", "--std", std)
    receipt = pt.read(out / "receipt.json")
    env = receipt["envelope"]
    pt.require(
        env["target"] == "limits.plumb"
        and env["compiler_sha256"] == pt.digest(cli)
        and env["workspace_lock_sha256"] == pt.LIMITS
        and env["std_lock_sha256"] == pt.LIB["positional"],
        "different finite-step receipt",
    )
    expected = dict.fromkeys(
        ("positive_nodes", "matter", "radius", "scale"), "conditional_result"
    )
    expected.update(smaller_quadratic="conflict", empty_sum="domain_violation")
    results = {}
    for k, f in receipt["body"]["findings"].items():
        d = f["disposition"]
        results[k] = (
            d["outcome"]["outcome"] if d["disposition"] == "evaluated" else d["reason"]
        )
    pt.require(results == expected, "finite-step control changed")
    print("Plumb confirmed the constants, negative control and refusal")


def witness_input(cli, library, root, tag, expected):
    dest = root / tag
    out = dest / "result"
    receipt = pt.read(out / "receipt.json")
    env = receipt["envelope"]
    pt.require(
        env["target"] == "point.plumb"
        and env["compiler_sha256"] == pt.digest(cli)
        and env["workspace_lock_sha256"] == pt.digest(dest / "study/plumb.lock")
        and env["std_lock_sha256"] == pt.LIB[tag],
        "changed witness receipt",
    )
    run(
        dest / "study",
        cli,
        "--offline",
        "replay",
        out,
        "--target",
        "point.plumb",
        "--std",
        library,
    )
    body = receipt["body"]
    summary = body["audit_summary"]
    h, b, c, M, shift = pt.WITNESSES[tag]
    fixed = {
        "little_h": h,
        "b": b,
        "bc": c,
        "M_B": M + " mag",
        "shift": shift + " mag",
        "delay": "0.25 Gyr",
    }
    pt.require(
        summary["status"] == "accommodation"
        and summary["coverage"] == "complete"
        and summary["tested_domain"]["fixed"] == fixed
        and body["scope_id"] == "std.cosmology.expansion",
        "different feasible point",
    )
    for key, score in zip(("ladder", "sn_shape", "early"), expected, strict=True):
        finding = body["findings"]["std.cosmology.expansion::" + key]
        pt.require(
            finding["disposition"]["outcome"]["outcome"] == "compared", "no score"
        )
        m = finding["measures"]
        value = m["chi2"] if "chi2" in m else m["chi2.hi"]
        for x in value.values() if isinstance(value, dict) else [value]:
            pt.require(
                abs(score - pt.R(pt.q(x))) < pt.R("1e-10"), "different score " + key
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("plumb", "source", "background", "lake", "work"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    cli, root, background, lake, out = (
        p.resolve(strict=False) for p in vars(args).values()
    )
    ctx.prec = 192
    nu = pt.neutrino()
    out.mkdir(parents=True, exist_ok=False)
    limits(cli, root / "std", out / "limits")
    inputs = []
    for tag, folder in (("positional", root), ("mapped", background)):
        std = folder / "std"
        s = pt.shape(std, tag)
        center, V = pt.acoustic(std)
        pt.test_point(s, center, V, nu)
        witness_input(cli, std, background, tag, pt.witness(s, nu))
        inputs.append(s)
    formal(lake, out / "fresh", inputs)


if __name__ == "__main__":
    main()
