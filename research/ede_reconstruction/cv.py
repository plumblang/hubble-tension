"""Apply a fixed linear control variate to paired particle runs."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.fft import irfftn, rfftn

import artifacts
import recon_probe as r


def transform(path, spectra=artifacts.DATA):
    run = artifacts.validate_run(artifacts.read_json(path))
    artifacts.require("fit" in run, "control variate already applied")
    r.TRACER_INDEX = run["tracer_index"]
    r.DATA = Path(spectra)
    n, length = run["n"], run["length"]
    nc = n**3
    dx = length / n
    fid = r.load("fid")
    sample = {}
    mean = {}
    for name in ("fid", "ede"):
        lin = r.load(name)
        geom = (
            np.array(
                [lin.dm[r.TRACER_INDEX] / fid.dm[r.TRACER_INDEX]] * 2
                + [lin.dh[r.TRACER_INDEX] / fid.dh[r.TRACER_INDEX]]
            )
            * lin.h
            / fid.h
        )
        native = length * geom
        kgrid, _ = r.vectors(n, length)
        knative = tuple(kgrid[i] / geom[i] for i in range(3))
        k2 = sum(v * v for v in knative)
        k = np.sqrt(k2)
        p = np.exp(
            np.interp(
                np.log(np.maximum(k, lin.k[0])),
                np.log(lin.k),
                np.log(lin.pk[r.TRACER_INDEX + 1]),
            )
        ).astype(np.float32)
        p[k2 == 0] = 0
        mu2 = np.zeros_like(k2)
        np.divide(knative[2] ** 2, k2, out=mu2, where=k2 > 0)
        b = (
            1
            + (run["bias"] - 1) * np.exp(-0.5 * k2 * 5.0**2)
            + lin.growth[r.TRACER_INDEX] * mu2
        )
        cic = np.ones_like(k2)
        for axis in kgrid:
            cic *= np.sinc(axis * dx / (2 * np.pi)) ** 2
        amp = b * cic
        ps = nc * p / np.prod(native) * amp**2
        expected = irfftn(ps, s=(n,) * 3, workers=2)
        mean[name] = r.bin_correlations(expected, length)
        sample[name] = dict(p=p, amp=amp, native=native)

    xi_new = {key: [] for key in run["xi"]}
    for seed in range(run["seeds"]):
        rng = np.random.default_rng(20261213 + seed)
        noise = rng.standard_normal((n, n, n), dtype=np.float32)
        fk = rfftn(noise, workers=2)
        for name in ("fid", "ede"):
            info = sample[name]
            dk = fk * np.sqrt(nc * info["p"] / np.prod(info["native"])) * info["amp"]
            corr = irfftn(dk * dk.conj(), s=(n,) * 3, workers=2).real / nc
            realized = r.bin_correlations(corr, length)
            for phase in ("pre", "post"):
                key = name + "_" + phase
                xi_new[key].append(
                    (np.array(run["xi"][key][seed]) - realized + mean[name]).tolist()
                )
    run["xi"] = xi_new
    run.pop("fit", None)
    run["control_variate"] = (
        "subtract the same-phase linear Kaiser plus Lagrangian-bias CIC "
        "correlation and add its discrete-mode expectation"
    )
    return artifacts.validate_run(run)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--spectra", type=Path, default=artifacts.DATA)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    out = args.out or args.run.with_name(args.run.stem + "_cv.json")
    out.write_text(json.dumps(transform(args.run, args.spectra)) + "\n")
    print(out)


if __name__ == "__main__":
    main()
