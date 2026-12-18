"""Transport the frozen histories to the actual DeepDive spectroscopic redshifts."""

import csv
import io

import numpy as np

from histories import W, T
from observations import HERE, K, pinned, options, write
from search import PANELS, Study
from validation import results, PROBES
from monotone import panel_for, loaded

PINS = {
    "membership": "ad674e9398d493a6587c6c5b314e5e4fef1d0b500c6c79699f9da7efad8a0b6a",
    "ages": "e9a929006ea206a1cee83bdcbe754941abf84641674017fa1d37c4d3f8572e86",
    "contrasts": "5974ea0580779f8ea589001faae5629c747037b8be37d5d9b4684c32ce74bc13",
    "matches": "7ce24a39c6d126f7b7c1071708fa9df140c6c12cd402da861177cfdee6e65c39",
}
LIBRARIES = ("galaxev", "emiles", "fsps")


def data(key):
    raw = pinned(HERE.parent / "chronometry" / (key + ".csv"), PINS[key])
    return list(csv.DictReader(io.StringIO(raw.decode())))


def elapsed(r, lo, hi):
    span = hi - lo
    z = lo[:, None] + span[:, None] * T
    rate = r.model.evaluate(z.ravel(), r.theta)[0].reshape(z.shape)
    return ((rate / (1 + z)) @ W) * span * K / r.theta[0]


def main():
    args = options()
    study = Study(args)
    ages = {
        (r["object"], r["library"]): float(r["age_Gyr"])
        for r in data("ages")
        if r["fit"] == "ssp"
    }
    members = data("membership")
    redshift = {r["object"]: float(r["z"]) for r in members}
    groups = {
        g: tuple(
            tuple(r["object"] for r in members if r["group"] == g and r["side"] == side)
            for side in ("low", "high")
        )
        for g in ("mass", "mass_av")
    }
    contrast = {
        (r["group"], r["proxy"]): float(r["difference"]) for r in data("contrasts")
    }

    def summary(r, lo, hi, lib):
        z1, z2 = [np.array([redshift[k] for k in g]) for g in (lo, hi)]
        if len(lo) != 4 or len(hi) != 4 or max(z1) >= min(z2):
            raise ValueError("membership")
        pred = elapsed(r, z1, z2).mean()
        proxy = np.mean([ages[x, lib] for x in lo]) - np.mean(
            [ages[x, lib] for x in hi]
        )
        return proxy, pred, pred - proxy

    comparisons = []
    sets = []
    for name in ("des", "des_step", "pp", "pp_ceph"):
        panel = study.panel(PANELS[name])
        fits = {
            r.model.label: r
            for r in results(args.out, name, panel)
            if r.model.label in PROBES
        }
        if name != "pp_ceph":
            other = panel_for(study, name)
            fits.update(
                {
                    r.model.label: r
                    for r in loaded(args.out, other, name)
                    if r.model.label in ("p1_34", "p1_457")
                }
            )
        for key, r in fits.items():
            for lib in LIBRARIES:
                for group, (lo, hi) in groups.items():
                    d, p, b = summary(r, lo, hi, lib)
                    if abs(d - contrast[group, lib + "_ssp"]) > 1e-8:
                        raise ValueError("stellar contrast")
                    comparisons.append([name, key, group, lib, d, p, b])
                shifts = []
                for match in data("matches"):
                    if match["group"] != "mass":
                        continue
                    d, p, b = summary(
                        r, match["low"].split("|"), match["high"].split("|"), lib
                    )
                    if abs(d - float(match[lib + "_Gyr"])) > 1e-8:
                        raise ValueError("membership average")
                    shifts.append([d, p, b])
                if len(shifts) != 40:
                    raise ValueError("mass memberships")
                values = np.array(shifts)
                sets.append(
                    [
                        name,
                        key,
                        lib,
                        len(values),
                        *values.min(axis=0),
                        *values.max(axis=0),
                    ]
                )
    write(
        args.out / "populations.csv",
        "panel model membership library SSP_Gyr predicted_Gyr formation_minus_bias_Gyr",
        comparisons,
    )
    write(
        args.out / "memberships.csv",
        "panel model library n min_SSP min_expected min_delay_minus_bias max_SSP max_expected max_delay_minus_bias",
        sets,
    )


if __name__ == "__main__":
    main()
