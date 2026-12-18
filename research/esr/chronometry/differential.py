"""Development contrasts for actual galaxies, never a new independent H(z) datum."""

import csv
from functools import lru_cache
import itertools
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad

from spectra import arguments, bands, groups, reduce_archive, save
from starlight import stellar_fits
from injection import inject
from profiles import profile_pairs

PILOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PILOT))
from stress import K, LOG  # noqa: E402


def frozen():
    with (PILOT / "screens.csv").open() as f:
        return {
            r["model"]: tuple(float(r[k]) for k in ("a", "b"))
            for r in csv.DictReader(f)
            if r["nuisance"] == "loss2" and r["model"] in ("lcdm", "stretch")
        }


@lru_cache(None)
def lookback(z, name, p):
    return (
        K
        * quad(lambda x: np.exp(-0.5 * LOG[name](x, p)) / x, 1, 1 + z, epsabs=1e-13)[0]
    )


def summarize(a, b, paired):
    a, b = np.array(a), np.array(b)
    delta = a.mean() - b.mean()
    if paired:
        errors = (a - b).std(ddof=1) / np.sqrt(len(a))
        delete = (len(a) * delta - a + b) / (len(a) - 1)
    else:
        errors = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
        delete = np.r_[
            (a.sum() - a) / (len(a) - 1) - b.mean(),
            a.mean() - (b.sum() - b) / (len(b) - 1),
        ]
    return [delta, errors, min(delete), max(delete)]


def match_sets(a, b, number, match_av):
    # Average differences depend on membership only. Count distinct memberships once.
    for lo in itertools.combinations(a, number):
        for hi in itertools.combinations(b, number):
            if any(
                all(
                    abs(x.mass - y.mass) <= 0.1
                    and (not match_av or abs(x.av - y.av) <= 0.3)
                    for x, y in zip(lo, perm, strict=True)
                )
                for perm in itertools.permutations(hi)
            ):
                yield lo, hi


def contrasts(args, sample, ages):
    selections = dict(groups(sample))
    values = {
        "Dn": {g.key: bands(g)[1][0] for g in sample},
        "Dn_edges": {g.key: bands(g)[1][2] for g in sample},
        **ages,
    }
    galaxies = []
    contrasts = []
    alternatives = []
    models = frozen()
    for name, (a, b) in selections.items():
        for aa in (a, b):
            for i, g in enumerate(aa):
                galaxies.append([name, "low" if aa is a else "high", i + 1, g.key, g.z])
        if min(len(a), len(b)) < 2:
            continue
        dt = [
            np.mean([lookback(g.z, model, p) for g in b])
            - np.mean([lookback(g.z, model, p) for g in a])
            for model, p in models.items()
        ]
        paired = name in ("mass", "mass_av", "program_mass")
        for key, y in values.items():
            summary = summarize(*([y[g.key] for g in gs] for gs in (a, b)), paired)
            contrasts.append(
                [
                    name,
                    key,
                    len(a),
                    len(b),
                    np.mean([g.z for g in a]),
                    np.mean([g.z for g in b]),
                    *summary,
                    *dt,
                    *(
                        [summary[0] - t for t in dt]
                        if not key.startswith("Dn")
                        else ["", ""]
                    ),
                ]
            )
        if name in ["mass", "mass_av"]:
            for x, y in match_sets(*selections["joint"], len(a), name == "mass_av"):
                changes = [
                    np.mean([values[k][g.key] for g in x])
                    - np.mean([values[k][g.key] for g in y])
                    for k in ("Dn", "galaxev_ssp", "emiles_ssp", "fsps_ssp")
                ]
                alternatives.append(
                    [
                        name,
                        "|".join(g.key for g in x),
                        "|".join(g.key for g in y),
                        *changes,
                    ]
                )
    save(args.out / "membership.csv", "group side index object z", galaxies)
    save(
        args.out / "contrasts.csv",
        "group proxy low_n high_n low_z high_z difference sampling_SE delete_min delete_max lcdm_Gyr stretch_Gyr bias_lcdm_Gyr bias_stretch_Gyr",
        contrasts,
    )
    save(
        args.out / "matches.csv",
        "group low high Dn galaxev_Gyr emiles_Gyr fsps_Gyr",
        alternatives,
    )


def older(args):
    # Figure 2, PDF page 3. Vector coordinates in points. Do not silently
    # equate the plotted abscissa of the H point with the printed Table 1 value.
    slope, intercept = np.polyfit(
        [133.866, 211.373, 288.739, 366.246, 443.752], [0, 0.5, 1, 1.5, 2], 1
    )
    z1, z2, zeff = slope * np.array([416.660, 454.366, 435.513]) + intercept
    rows = []
    for label, lo, hi, z in [
        ("figure", z1, z2, zeff),
        ("table_factor", z1, z2, 1.965),
        ("constant_H_transport", 1.8, 2.2, 1.965),
    ]:
        k = K * (
            (hi - lo) / (1 + z)
            if label != "constant_H_transport"
            else np.log((1 + hi) / (1 + lo))
        )
        intervals = [k / h for h in [236.9, 186.5, 136.1]]
        predicted = [
            lookback(hi, m, p) - lookback(lo, m, p) for m, p in frozen().items()
        ]
        rows.append([label, lo, hi, z, *intervals, *predicted])
    save(
        args.out / "older.csv",
        "reconstruction low_z high_z z_factor dt_low dt_centre dt_high lcdm_Gyr stretch_Gyr",
        rows,
    )


def main():
    args = arguments()
    sample = reduce_archive(args)
    ages, profiles = stellar_fits(args, sample)
    inject(args, sample)
    profile_pairs(args, sample, profiles, lookback, frozen())
    contrasts(args, sample, ages)
    older(args)


if __name__ == "__main__":
    main()
