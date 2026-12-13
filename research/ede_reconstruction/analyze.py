"""Summarize paired EDE-minus-fiducial dilation responses and jackknife sampling error."""

import argparse
import json
from pathlib import Path
import numpy as np
import artifacts
import recon_probe as r


def calculate(xi, indices, fid):
    fits = r.fit_means(fid, {key: value[indices] for key, value in xi.items()})
    refused = {
        key: value["refused"] for key, value in fits.items() if "refused" in value
    }
    out = {}
    for phase in ("pre", "post"):
        if any(f"{name}_{phase}" in refused for name in ("fid", "ede")):
            continue
        c, e = (fits[f"{name}_{phase}"] for name in ("fid", "ede"))
        cshift = np.array(c["fitted"]) / c["truth"]
        eshift = np.array(e["fitted"]) / e["truth"]
        q = eshift / cshift
        out[phase] = (
            np.array([q[0], q[1], q[0] * q[1] ** (-1 / 3), q[0] * q[1] ** (2 / 3)]) - 1
        )
    if "pre" in out and "post" in out:
        out["reconstruction_only"] = out["post"] - out["pre"]
    return out, fits, refused


def summarize(path, spectra=artifacts.DATA):
    data = artifacts.validate_run(artifacts.read_json(path))
    r.TRACER_INDEX = data["tracer_index"]
    r.DATA = Path(spectra)
    xi = {key: np.array(value) for key, value in data["xi"].items()}
    fid = r.load("fid")
    n = len(xi["fid_pre"])
    artifacts.require(n == data["seeds"], "wrong phase count")
    full, fits, refused = calculate(xi, np.arange(n), fid)
    output = dict(
        tracer_index=r.TRACER_INDEX,
        tracer=data["tracer"],
        seeds=n,
        frame=artifacts.FRAME,
        shift_axes=list(artifacts.SHIFT_AXES),
        source_density=data["source_density"],
        count_range=[
            min(row["count"] for row in data["rows"]),
            max(row["count"] for row in data["rows"]),
        ],
        fit=fits,
        refused=refused,
        phases={},
    )
    jack = (
        [
            calculate(xi, np.array([j for j in range(n) if j != i]), fid)
            for i in range(n)
        ]
        if n >= 3
        else []
    )
    for key in full:
        phase = dict(differential_pct=(100 * full[key]).tolist())
        phase["jackknife_refusals"] = sum(key not in entry[0] for entry in jack)
        if jack and not phase["jackknife_refusals"]:
            values = np.array([entry[0][key] for entry in jack])
            se = np.sqrt(
                (n - 1) / n * np.sum((values - values.mean(axis=0)) ** 2, axis=0)
            )
            phase["jackknife_se_pct"] = (100 * se).tolist()
        if n >= 4:
            phase["halves_pct"] = []
            for ix in (np.arange(n // 2), np.arange(n // 2, n)):
                result, _, _ = calculate(xi, ix, fid)
                phase["halves_pct"].append(
                    None if key not in result else (100 * result[key]).tolist()
                )
        if r.TRACER_INDEX == 0:
            for field in ("differential_pct", "jackknife_se_pct"):
                if field in phase:
                    phase[field] = [phase[field][0], None, None, None]
            phase["halves_pct"] = [
                None if x is None else [x[0], None, None, None]
                for x in phase.get("halves_pct", [])
            ]
        output["phases"][key] = phase
    return artifacts.validate_analysis(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--spectra", type=Path, default=artifacts.DATA)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    result = summarize(args.run, args.spectra)
    rendered = json.dumps(result, indent=2) + "\n"
    if args.out:
        args.out.write_text(rendered)
    print(rendered, end="")


if __name__ == "__main__":
    main()
