#!/usr/bin/env python3
"""Batch arXiv triage harness for self-contained one-file-per-paper Plumb candidates.

Audits every `*.plumb` file in `--papers-dir` (default: `papers/`) against ONE
locked referee scope (default: `hubble.backbone_t1`) via `plumb audit`, using an
optional sibling `<stem>.witness.json` when present.

Candidates are refused if they declare an inline `audit ... against ...`
directive (attempting to choose their own scope), lack an unambiguous `theory`
declaration, or fail Plumb's candidate whitelist / compilation checks.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
from typing import Any


INLINE_AUDIT_RE = re.compile(r"^\s*audit\s+[A-Za-z_][A-Za-z0-9_]*\s+against\b")
THEORY_DECL_RE = re.compile(r"^\s*theory\s+([A-Za-z_][A-Za-z0-9_]*)\b")


def strip_line_comment(line: str) -> str:
    in_str = False
    escaped = False
    for idx, ch in enumerate(line):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_str:
            escaped = True
            continue
        if ch == '"':
            in_str = not in_str
            continue
        if not in_str and ch == "-" and idx + 1 < len(line) and line[idx + 1] == "-":
            return line[:idx]
    return line


def inspect_candidate_source(path: Path) -> tuple[str | None, str | None]:
    """Return (theory_name, refusal_reason).

    Refuses any candidate with an inline `audit ... against ...` directive so
    candidates can never substitute their own scope for the locked referee scope.
    """
    theories: list[str] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        code = strip_line_comment(raw_line)
        if INLINE_AUDIT_RE.match(code):
            return None, "inline `audit ... against ...` directive is forbidden in batch triage"
        m = THEORY_DECL_RE.match(code)
        if m:
            theories.append(m.group(1))
    if not theories:
        return None, "no top-level `theory` declaration found"
    if len(theories) == 1:
        return theories[0], None
    if path.stem in theories:
        return path.stem, None
    return None, f"ambiguous theories {theories}; declare a single theory or match filename `{path.stem}`"


def parse_rational_float(raw: str | None) -> float | None:
    if raw is None:
        return None
    text = raw.strip()
    if not text:
        return None
    try:
        return float(Fraction(text))
    except (ValueError, ZeroDivisionError):
        try:
            return float(text)
        except ValueError:
            return None


def fmt_num(val: float | None, digits: int = 2) -> str:
    if val is None:
        return "-"
    return f"{val:.{digits}f}"


def extract_chi2(finding: dict[str, Any]) -> dict[str, float | None]:
    measures = finding.get("measures") or {}
    lo = parse_rational_float(measures.get("chi2_min.lo") or measures.get("chi2.lo"))
    hi = parse_rational_float(measures.get("chi2_min.hi") or measures.get("chi2.hi"))
    return {"lo": lo, "hi": hi}


def block_short_name(obligation_id: str, scope: str) -> str:
    prefix = f"{scope}::"
    return obligation_id[len(prefix) :] if obligation_id.startswith(prefix) else obligation_id


def disposition_label(disp: dict[str, Any]) -> str:
    if "outcome" in disp and isinstance(disp["outcome"], dict):
        return str(disp["outcome"].get("outcome", "unknown"))
    return str(disp.get("disposition", "unknown"))


def audit_one_paper(
    paper: Path,
    root: Path,
    plumb_bin: str,
    scope: str,
    receipts_root: Path,
    std_dir: Path | None,
) -> dict[str, Any]:
    rel_paper = str(paper.relative_to(root)) if paper.is_relative_to(root) else str(paper)
    stem = paper.stem
    witness_path = paper.with_name(f"{stem}.witness.json")
    has_witness = witness_path.is_file()

    t0 = time.monotonic()
    theory, refusal = inspect_candidate_source(paper)
    if refusal is not None:
        return {
            "paper": stem,
            "file": rel_paper,
            "theory": None,
            "scope": scope,
            "witness": str(witness_path.relative_to(root)) if has_witness and witness_path.is_relative_to(root) else (str(witness_path) if has_witness else None),
            "compile_status": "refused",
            "status": "refused",
            "next_action": "fix_candidate",
            "error": refusal,
            "complexity": None,
            "exceeded_limits": [],
            "unused_parameters": [],
            "global_joint": None,
            "blocks": {},
            "conflict_cores": [],
            "uncovered_probes": [],
            "ir_sha256": None,
            "receipt_path": None,
            "elapsed_s": round(time.monotonic() - t0, 3),
        }

    assert theory is not None
    out_dir = receipts_root / stem
    if out_dir.exists():
        shutil.rmtree(out_dir)

    cmd = [
        plumb_bin,
        "audit",
        rel_paper,
        "--theory",
        theory,
        "--scope",
        scope,
        "--out",
        str(out_dir),
        "--json",
    ]
    if has_witness:
        rel_wit = str(witness_path.relative_to(root)) if witness_path.is_relative_to(root) else str(witness_path)
        cmd.extend(["--witness", rel_wit])
    if std_dir is not None:
        cmd.extend(["--std", str(std_dir.resolve())])

    proc = subprocess.run(
        cmd,
        cwd=root,
        env={**os.environ, "TMPDIR": "/tmp"},
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    elapsed_s = round(time.monotonic() - t0, 3)

    receipt_file = out_dir / "receipt.json"
    if proc.returncode != 0 or not receipt_file.is_file():
        err_msg = (proc.stderr or proc.stdout).strip()
        return {
            "paper": stem,
            "file": rel_paper,
            "theory": theory,
            "scope": scope,
            "witness": str(witness_path.relative_to(root)) if has_witness and witness_path.is_relative_to(root) else (str(witness_path) if has_witness else None),
            "compile_status": "error",
            "status": "refused",
            "next_action": "fix_candidate",
            "error": err_msg[:1000],
            "complexity": None,
            "exceeded_limits": [],
            "unused_parameters": [],
            "global_joint": None,
            "blocks": {},
            "conflict_cores": [],
            "uncovered_probes": [],
            "ir_sha256": None,
            "receipt_path": None,
            "elapsed_s": elapsed_s,
        }

    receipt = json.loads(receipt_file.read_text(encoding="utf-8"))
    body = receipt["body"]
    summary = body.get("audit_summary") or {}
    findings: dict[str, Any] = body.get("findings") or {}

    blocks: dict[str, Any] = {}
    conflict_cores: list[dict[str, Any]] = []
    uncovered_probes: list[dict[str, Any]] = []
    global_joint_info: dict[str, Any] | None = None

    for ob_id, finding in sorted(findings.items()):
        short = block_short_name(ob_id, scope)
        disp = finding.get("disposition") or {}
        label = disposition_label(disp)
        measures = finding.get("measures") or {}
        chi2 = extract_chi2(finding)

        entry: dict[str, Any] = {
            "status": label,
            "chi2": chi2,
        }
        if disp.get("reason"):
            entry["reason"] = disp["reason"]
        if disp.get("blocked_by"):
            entry["blocked_by"] = disp["blocked_by"]
        if measures.get("joint.excluded"):
            entry["joint_excluded"] = measures["joint.excluded"]

        if short == "global_joint":
            joint_blocks = [
                block_short_name(b, scope)
                for b in measures.get("joint.blocks", "").split(",")
                if b
            ]
            global_joint_info = {
                "status": label,
                "chi2": chi2,
                "blocks": joint_blocks,
                "excluded": measures.get("joint.excluded"),
            }
        else:
            blocks[short] = entry

        if label in ("blocked", "unassessed", "out_of_scope"):
            uncovered_probes.append(
                {
                    "block": short,
                    "status": label,
                    "reason": disp.get("reason"),
                    "blocked_by": disp.get("blocked_by"),
                }
            )
        if measures.get("joint.excluded"):
            uncovered_probes.append(
                {
                    "block": short,
                    "status": "joint_excluded",
                    "reason": "overlapping_data",
                    "blocked_by": measures["joint.excluded"],
                }
            )

        if measures.get("conflict_cores") or measures.get("conflict_core"):
            raw_cores = measures.get("conflict_cores") or measures.get("conflict_core")
            cores_list = [c.strip() for c in raw_cores.split(";") if c.strip()]
            conflict_cores.append(
                {
                    "block": short,
                    "cores": cores_list,
                    "minimal": measures.get("conflict_core.minimal"),
                    "complete": measures.get("conflict_cores.complete"),
                }
            )

    rel_receipt = str(receipt_file.relative_to(root)) if receipt_file.is_relative_to(root) else str(receipt_file)
    return {
        "paper": stem,
        "file": rel_paper,
        "theory": theory,
        "scope": scope,
        "witness": str(witness_path.relative_to(root)) if has_witness and witness_path.is_relative_to(root) else (str(witness_path) if has_witness else None),
        "compile_status": "ok",
        "status": summary.get("status", "unknown"),
        "next_action": summary.get("next_action", "unknown"),
        "error": None,
        "complexity": summary.get("complexity"),
        "exceeded_limits": summary.get("exceeded_limits", []),
        "unused_parameters": summary.get("unused_parameters", []),
        "global_joint": global_joint_info,
        "blocks": blocks,
        "conflict_cores": conflict_cores,
        "uncovered_probes": uncovered_probes,
        "ir_sha256": body.get("ir_sha256"),
        "receipt_path": rel_receipt,
        "elapsed_s": elapsed_s,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines: list[str] = []
    lines.append(f"# Plumb Hubble Triage Report (`{report['scope']}`)")
    lines.append("")
    lines.append(f"- **Papers directory:** `{report['papers_dir']}`")
    lines.append(f"- **Locked scope:** `{report['scope']}`")
    lines.append(f"- **Candidates audited:** {len(report['results'])}")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append(
        "| Paper | Theory | Compile | Verdict | Next Action | Price (free / lit / drop) | Joint chi2 | Conflict Cores (MUS) | Uncovered Probes |"
    )
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")

    for r in report["results"]:
        comp = r.get("complexity") or {}
        if comp:
            price_str = (
                f"{comp.get('price', '-')} "
                f"({comp.get('free_parameters', 0)}/{comp.get('numeric_literals', 0)}/{comp.get('dropped_assumptions', 0)})"
            )
        else:
            price_str = "-"

        gj = r.get("global_joint")
        if gj and gj.get("chi2"):
            lo, hi = gj["chi2"].get("lo"), gj["chi2"].get("hi")
            if gj["status"] == "unresolved" and hi is not None and hi > 1e6:
                chi2_str = "unresolved"
            elif lo is not None and hi is not None:
                chi2_str = f"{fmt_num(hi)}" if abs(hi - lo) < 1e-6 else f"[{fmt_num(lo)}, {fmt_num(hi)}]"
                chi2_str = f"{gj['status']}: {chi2_str}"
            else:
                chi2_str = f"{gj['status']}: {fmt_num(hi if hi is not None else lo)}"
        else:
            chi2_str = "-"

        if r["conflict_cores"]:
            mus_parts = []
            for entry in r["conflict_cores"]:
                tag = "; ".join(entry["cores"])
                if entry.get("minimal") == "proved":
                    tag += " (proved)"
                mus_parts.append(f"`{tag}`")
            mus_str = ", ".join(mus_parts)
        else:
            mus_str = "-"

        if r["uncovered_probes"]:
            unc_parts = []
            for u in r["uncovered_probes"]:
                why = u.get("blocked_by") or u.get("reason") or u["status"]
                unc_parts.append(f"`{u['block']}` ({why})")
            unc_str = ", ".join(unc_parts)
        else:
            unc_str = "none"

        lines.append(
            f"| `{r['paper']}` | `{r['theory'] or '-'}` | `{r['compile_status']}` | "
            f"**`{r['status']}`** | `{r['next_action']}` | {price_str} | {chi2_str} | {mus_str} | {unc_str} |"
        )

    lines.append("")
    lines.append("## Per-Paper Details")
    lines.append("")
    for r in report["results"]:
        lines.append(f"### `{r['paper']}` (`{r['file']}`)")
        lines.append("")
        lines.append(f"- **Theory:** `{r['theory']}`")
        lines.append(f"- **Witness:** `{r['witness'] or 'none (full-box search)'}`")
        lines.append(f"- **Compile:** `{r['compile_status']}` | **Verdict:** `{r['status']}` | **Next action:** `{r['next_action']}`")
        if r.get("error"):
            lines.append(f"- **Error:** `{r['error']}`")
            lines.append("")
            continue
        comp = r.get("complexity") or {}
        lines.append(
            f"- **Complexity:** price={comp.get('price')}, free_parameters={comp.get('free_parameters')}, "
            f"numeric_literals={comp.get('numeric_literals')}, dropped_assumptions={comp.get('dropped_assumptions')}, "
            f"candidate_assumptions={comp.get('candidate_assumptions')}"
        )
        if r.get("receipt_path"):
            lines.append(f"- **Receipt:** `{r['receipt_path']}` (`ir_sha256={r['ir_sha256']}`)")
        if r.get("global_joint"):
            gj = r["global_joint"]
            excl = gj.get("excluded") or "none"
            lines.append(
                f"- **Global joint:** `{gj['status']}` over {len(gj['blocks'])} blocks "
                f"(`{', '.join(gj['blocks'])}`); `joint.excluded`: {excl}"
            )
        lines.append("")
        lines.append("| Block | Status | chi2_lo | chi2_hi | Detail |")
        lines.append("| --- | --- | ---: | ---: | --- |")
        for blk, info in sorted(r["blocks"].items()):
            detail = info.get("blocked_by") or info.get("reason") or ""
            lines.append(
                f"| `{blk}` | `{info['status']}` | {fmt_num(info['chi2'].get('lo'))} | "
                f"{fmt_num(info['chi2'].get('hi'))} | {detail} |"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--papers-dir", type=Path, default=Path("papers"))
    parser.add_argument("--scope", default="hubble.backbone_t1")
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--std", type=Path, default=None)
    parser.add_argument("--out-dir", type=Path, default=Path("papers/triage"))
    parser.add_argument("--report-md", type=Path, default=None)
    parser.add_argument("--report-json", type=Path, default=None)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    papers_dir = args.papers_dir if args.papers_dir.is_absolute() else (root / args.papers_dir)
    out_dir = args.out_dir if args.out_dir.is_absolute() else (root / args.out_dir)
    receipts_root = out_dir / "receipts"
    receipts_root.mkdir(parents=True, exist_ok=True)

    papers = sorted(p for p in papers_dir.glob("*.plumb") if p.is_file())
    if not papers:
        raise SystemExit(f"No .plumb candidate files found in {papers_dir}")

    def run_one(p: Path) -> dict[str, Any]:
        return audit_one_paper(p, root, args.plumb, args.scope, receipts_root, args.std)

    max_workers = max(1, min(args.jobs, len(papers)))
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        results = list(pool.map(run_one, papers))

    report = {
        "schema_version": "plumb-hubble.triage/v1",
        "scope": args.scope,
        "papers_dir": str(papers_dir.relative_to(root)) if papers_dir.is_relative_to(root) else str(papers_dir),
        "results": results,
    }

    report_json_path = args.report_json or (out_dir / "triage_report.json")
    report_md_path = args.report_md or (out_dir / "triage_report.md")
    if not report_json_path.is_absolute():
        report_json_path = root / report_json_path
    if not report_md_path.is_absolute():
        report_md_path = root / report_md_path

    report_json_path.parent.mkdir(parents=True, exist_ok=True)
    report_md_path.parent.mkdir(parents=True, exist_ok=True)
    report_json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    report_md_path.write_text(render_markdown(report), encoding="utf-8")

    for r in results:
        print(
            f"{r['paper']:24s} compile={r['compile_status']:7s} "
            f"status={r['status']:16s} next={r['next_action']:18s} "
            f"({r['elapsed_s']:.2f}s)",
            flush=True,
        )
    print(f"Wrote {report_md_path}")
    print(f"Wrote {report_json_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
