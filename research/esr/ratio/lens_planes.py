"""Double-plane geometry and the exact mass-sheet trade, conditional on flat FLRW."""

from contest import KEYS
from joint import MAIN, Bench, load_results, ratio
from releases import options, paper, require, write

# Johnson et al., Eqs. 10, 11 and 35. Systematic LOS widths are separate.
# Use z3 in the text for J1721. The Fig 6 label rounds it differently.
SYSTEMS = {
    "J1721": (0.184, 1.885, 2.382, 1.0166, 0.0011, 0.0011, 0.0026),
    "J0946": (0.222, 0.609, 2.035, 1.4090, 0.0077, 0.0035, 0.0090),
    "AGEL0353": (0.617, 1.460, 1.675, 1.0764, 0.0046, 0.0094, 0.0023),
}


def eta(I):
    a, b, c = I
    if not 0 < a < b < c:
        raise ValueError("lens and source order")
    return b * (c - a) / (c * (b - a))


def run(b):
    text = paper(b.args, "2611.09856v1", [9, 10, 11, 12, 13, 14])
    for vals in SYSTEMS.values():
        require(
            text,
            [
                f"{v:.3f}" if i < 3 else f"{-v if i == 4 else v:.4f}"
                for i, v in enumerate(vals)
            ],
        )
    rows = []
    for s in MAIN:
        fits = load_results(b.args.out, s, "expanded", b.panel(s, "expanded"))
        for k, p in fits.items():
            for name, (l, f, g, y, lo, hi, d) in SYSTEMS.items():
                I = p.model.evaluate([l, f, g], p.theta)[1]
                e = eta(I)
                # at kappa=0 evaluate zeta12 and vice versa
                required = (y - e) / (y - 1)
                los = 1 - y / e
                corners = [
                    (v - (1 + h) * e) / (v - 1)
                    for v in (y - lo, y + hi)
                    for h in (-d, d)
                ]
                a, c = min(corners), max(corners)
                if y - lo <= 1 or not a <= required <= c:
                    raise ValueError("imaging range")
                rows.append(
                    [
                        s,
                        k,
                        name,
                        l,
                        f,
                        g,
                        y,
                        lo,
                        hi,
                        d,
                        *I,
                        e,
                        required,
                        los,
                        a,
                        c,
                        ratio(p.model, p.theta),
                    ]
                )
    fields = "sample model lens z1 z2 z3 imaging minus plus los_width I1 I2 I3 eta zeta_at_zero_los kappa_at_zero_sheet zeta_min zeta_max R"
    write(b.args.out / "double_plane.csv", fields, rows)
    write(
        b.args.out / "double_focus.csv", fields, [row for row in rows if row[1] in KEYS]
    )


if __name__ == "__main__":
    run(Bench(options()))
