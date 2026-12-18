"""How much do the Figure 7 likelihoods change the conclusions from Table IX?"""

import csv

from joint import MAIN, PAIR_Z, Bench, all_curves, remove
from releases import MODELS, join, options, write
from reserve import DROP
from reserve import run as omit
from supplement import recovered

PREFIX = "chain_"


def replace(b):
    narrow = b.blocks["narrow"]
    galaxies = join(narrow.subset(narrow.z < 0.8), recovered(b.args.out))
    b.blocks["narrow"] = join(galaxies, b.forests["bao"])
    b.blocks[PREFIX + "expanded"] = join(
        galaxies, b.forests["full"], b.angular["des_mask"]
    )
    b.blocks[PREFIX + DROP] = remove(b.blocks["narrow"], [*PAIR_Z, 2.33])


def comparison(out):
    def table(file, s=None):
        with (out / file).open() as f:
            rows = {
                r["model"]: r
                for r in csv.DictReader(f)
                if s is None or r["sample"] == s
            }
        if set(rows) != set(MODELS):
            raise ValueError(file)
        return rows

    rows = []
    for sample in MAIN:
        for prefix in ("", PREFIX):
            fits = table("fits/" + prefix + "expanded_" + sample + ".csv")
            scores = table(prefix + "reserved.csv", sample)
            wins = table(prefix + "reserved_wins.csv")
            print(
                sample,
                prefix,
                "best Q",
                min(fits, key=lambda k: float(fits[k]["Q"])),
                "best raw",
                min(fits, key=lambda k: float(fits[k]["chi2"])),
                "common gains",
                [k for k, r in wins.items() if r["joint_both"] == "1"],
            )
            for k, v in fits.items():
                t = scores[k]
                a = wins[k]
                delta = [float(v[c]) - float(fits["lcdm"][c]) for c in ("chi2", "Q")]
                rows.append(
                    [
                        sample,
                        prefix.rstrip("_") or "table",
                        k,
                        *delta,
                        v["R"],
                        v["step"],
                        v["amp"],
                        t["pair"],
                        t["forest"],
                        t["mask"],
                        t["joint"],
                        t["refit_increase"],
                        t["from_clocks_sn_radial"],
                        a["both"],
                        a["joint_both"],
                    ]
                )
    write(
        out / "chain_contrast.csv",
        "sample input model dchi2 dQ R step amp pair forest mask joint restoration no_bao_radial wins_each wins_sum",
        rows,
    )


if __name__ == "__main__":
    bench = Bench(options())
    replace(bench)
    for s in MAIN:
        all_curves(bench, s, PREFIX + "expanded")
    omit(bench, prefix=PREFIX)
    comparison(bench.args.out)
