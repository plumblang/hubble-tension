"""High-z transient checks, with explicit duplicate and foreground exclusions."""

import csv
import re

import numpy as np

from fluxes import Data, Relation
from joint import MAIN, Bench, load_results
from releases import FOCUS, need, options, paper, write

FRB_REPO = "https://raw.githubusercontent.com/FRBs/FRB/95501a20e566fbeeb0638861e3ead16ddae9eeb9/frb/data/FRBs/"
FRB_FILE = "FRBs_base.csv"
FRB_PIN = "33ff2767da4750755e3496ada7c28dd27a495fa4d9e8a46adf5ce43ca679915c"


def radio(args):
    t = paper(args, "2507.18946v1", range(12, 16))
    vals = re.findall(
        r"FRB\s*(20\d{6}[A-Z])\s+(\d)\s+([\d.]+)\s+([-\d.]+)\s+([\d.]+)\s+([\d.]+)", t
    )
    if len(vals) != 117 or len({r[0] for r in vals}) != 117:
        raise ValueError("Table 6")
    rules = paper(args, "2507.18946v1", [4])
    exclusions = ["20221027A", "20240209A", "20190110C", "20191106C"]
    if (
        not all(k in rules for k in exclusions)
        or "15" not in rules
        or "selection" not in paper(args, "2511.16850v1", [1]).lower()
        or "host" not in paper(args, "2606.25214v1", [1]).lower()
    ):
        raise ValueError("FRB selection")
    path = need(args, FRB_REPO, FRB_FILE, FRB_PIN)
    with path.open() as stream:
        source = list(csv.DictReader(stream))
    catalog = {r["Name"].removeprefix("FRB"): float(r["z"]) for r in source if r["z"]}
    if len(source) != 183 or len(catalog) != 101:
        raise ValueError("FRB catalog")
    manifest = []
    retained = []
    for event, group, _, b, _, z in vals:
        reason = "retained"
        if event in exclusions:
            reason = "ambiguous" if event == exclusions[0] else "elliptical"
        elif abs(float(b)) <= 15:
            reason = "latitude"
        else:
            retained.append(float(z))
        manifest.append([event, group, z, reason, catalog.pop(event, "")])
    manifest.extend([k, "", "", "catalog_only", z] for k, z in sorted(catalog.items()))
    if len(retained) != 95 or max(retained) != 1.016:
        raise ValueError("published cut")
    write(args.out / "frb_overlap.csv", "event type z paper_cut public_z", manifest)
    return np.array(retained)


def amati(args):
    # Rest-frame E_p and measured bolometric fluence, eqs. 4.1 to 4.3.
    text = " ".join(paper(args, "2105.12692v3", range(28, 35)).split())
    tables = text.split("Table 7: A118")[1].split("Table 9:")[0].split("Table 8: A102")
    p = r"(\d{6}[A-Z]?) ([\d.]+) ([\d.]+)\s*± ([\d.]+) ([\d.]+)\s*± ([\d.]+)"
    rows = [re.findall(p, t) for t in tables]
    if [len(r) for r in rows] != [118, 102]:
        raise ValueError("GRB table")
    rows = rows[0] + rows[1]
    ids = np.array([t[0] for t in rows])
    z, Ep, sEp, S, sS = np.array([t[1:] for t in rows], float).T
    group = np.repeat([0, 1, 2], [25, 93, 102])
    first = group < 2
    dupe = ids == "051109A"
    if (
        len(set(ids)) != 219
        or sum(dupe) != 2
        or not np.all(z[dupe] == 2.346)
        or set(ids[first]) & set(ids[~first]) != {"051109A"}
    ):
        raise ValueError("unexpected overlap")
    keep = z <= 2.5
    strict = keep & (sEp / Ep <= 0.3) & (sS / S <= 0.3)
    choices = {
        "a118": first,
        "a102": ~first,
        "prefer_a118": first | ~dupe,
        "prefer_a102": ~first | ~dupe,
        "both_removed": ~dupe,
        "fractional_cut": strict & ~dupe,
    }
    write(
        args.out / "gamma_overlap.csv",
        "source id z " + " ".join(choices),
        [
            [int(g), k, v, *(int(m[i] and keep[i]) for m in choices.values())]
            for i, (g, k, v) in enumerate(zip(group, ids, z, strict=True))
        ],
    )
    for label, selection in choices.items():
        cut = keep & selection
        if len(set(ids[cut])) != sum(cut):
            raise ValueError("repeated GRB")
        # A log-space diagnostic at fixed redshift. Intercept absorbs H0 and units.
        yield Data(
            label,
            np.arange(len(ids))[cut],
            group[cut],
            z[cut],
            np.log10(Ep[cut] / 300),
            np.log10(S[cut] / (1 + z[cut])),
            (sEp / Ep)[cut] / np.log(10),
            (sS / S)[cut] / np.log(10),
            np.zeros(sum(cut)),
            0,
        )


def electron_response(m, t, z):
    # DM_IGM / unknown normalization at constant effective electron abundance.
    # Interchange the integral of r with that of I(z)=integral r to get
    # integral (1+z)r dz = (1+z) I(z) - integral I(z) dz.
    u, w = np.polynomial.legendre.leggauss(48)
    grid = z[:, None] * (1 + u) / 2
    r = m.evaluate(grid.ravel(), t)[0].reshape(grid.shape)
    return z / 2 * ((1 + grid) * r @ w)


def run(b):
    args = b.args
    z = radio(args)
    gamma = list(amati(args))
    tests, transfer, individual = [], [], []
    for s in MAIN:
        fits = load_results(args.out, s, "expanded", b.panel(s, "expanded"))
        baseline = {}
        for k in dict.fromkeys(("lcdm", *fits)):
            fit = fits[k]
            m, t = fit.model, fit.theta
            for d in gamma:
                if d.name != "prefer_a118" and k not in FOCUS:
                    continue
                values = d.inputs(m, t)
                levels = (
                    ["common", "group", "drift"]
                    if d.name != "a102"
                    else ["common", "drift"]
                )
                chi = []
                for level in levels:
                    q, slope, sigma, _, _, _, bound = Relation(d, values, level).fit()
                    if k == "lcdm":
                        baseline[(d.name, level)] = q
                    if chi and q > chi[-1] + 1e-5:
                        raise ValueError("non-nested gamma diagnostics")
                    chi.append(q)
                    tests.append(
                        [
                            s,
                            k,
                            d.name,
                            level,
                            len(d.z),
                            sum(d.z > 1.5),
                            q,
                            q - baseline[(d.name, level)],
                            chi[0] - q,
                            slope,
                            sigma,
                            bound,
                        ]
                    )
            if k not in FOCUS:
                continue
            dm = electron_response(m, t, z)
            u = m.evaluate(z, t)[0]
            if k == "lcdm":
                mean, control = dm, u
            a = mean @ dm / (dm @ dm)
            # At any z a compensating f_e(z)=r_ref(z)/r_model(z) matches the integral.
            v = control / u
            transfer.append(
                [
                    s,
                    k,
                    len(z),
                    max(z),
                    a,
                    np.max(abs(a * dm / mean - 1)),
                    min(v),
                    max(v),
                ]
            )
            for j, redshift in enumerate(z):
                individual.append([s, k, j, redshift, dm[j], a * dm[j] / mean[j], v[j]])
    write(
        args.out / "frb_response.csv",
        "sample model n zmax amplitude max_fraction min_compensator max_compensator",
        transfer,
    )
    write(
        args.out / "frb_kernels.csv",
        "sample model cut_index z response scaled_ratio electron_ratio",
        individual,
    )
    write(
        args.out / "gamma.csv",
        "sample model selection relation n above_1p5 minus2logL delta_lcdm common_excess slope scatter active",
        tests,
    )


if __name__ == "__main__":
    run(Bench(options()))
