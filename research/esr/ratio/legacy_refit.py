"""Swap complete old Gaussian ruler panels for DESI DR2. Never mix generations."""

from checks import points
from geometry import score
from heritage import surveys
from joint import MAIN, Bench, all_curves, check, load_results, ratio
from releases import FOCUS, join, options, write
from reserve import NONE


def panels(b):
    dr1, low, _, _ = surveys(b.args)
    return {"sdss": join(low, b.blocks["dr16_bao"]), "desi1": dr1}


def run(b):
    rows = []
    for name, g in panels(b).items():
        b.blocks[name] = g
        for s in MAIN:
            all_curves(b, s, name)
            p = b.panel(s, name)
            r = b.panel(s, NONE)
            original = points(b.args.out, s, NONE)
            trained = load_results(b.args.out, s, name, p)
            control = trained["lcdm"]
            for k, after in trained.items():
                before = original[k]
                u = r.result(before.model, before.theta)
                frozen = score(g, *before.values(g.z))[1]
                orig = r.result(before.model, after.theta)
                delta = orig.chi - u.chi
                residual = after.bao
                total = after.chi - u.chi
                if (
                    min(delta, total, frozen - total) < -1e-5
                    or abs(total - residual - delta) > 1.0e-5
                ):
                    raise ValueError((name, s, k, frozen, total, delta, residual))
                rows.append(
                    [
                        s,
                        name,
                        k,
                        ratio(before.model, before.theta),
                        ratio(after.model, after.theta),
                        frozen,
                        delta,
                        residual,
                        total,
                        after.chi - control.chi,
                        after.score - control.score,
                        after.amp[0],
                        after.offset,
                        check(p, after),
                    ]
                )
    fields = "sample ruler model before after frozen loss residual total dchi2 dQ amplitude step discrepancy"
    write(b.args.out / "legacy_refit.csv", fields, rows)
    write(
        b.args.out / "legacy_refit_focus.csv",
        fields,
        [r for r in rows if r[2] in FOCUS],
    )


if __name__ == "__main__":
    run(Bench(options()))
