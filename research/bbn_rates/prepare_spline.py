"""Exact not-a-knot cubic spline coefficients of the September 2024 PRIMAT D/H table.

Reads the byte-pinned table as exact rationals, solves the tensor-product
not-a-knot cubic spline through the printed D/H and sig(D/H) (first along
Ombh2, then along DeltaN) and checks every nodal identity. With --write it
rewrites the generated block of primat_interpolation.plumb; otherwise it
requires the committed block to match the exact solve verbatim.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODULE = HERE / "primat_interpolation.plumb"
DIGEST = "6e308488cebdc9850b597d969555aa3406ecbb835a06fcb9c00dac83325234a4"
URL = ("https://raw.githubusercontent.com/CyrilPitrou/primat_tools/"
       "f51331aad86fa62ccc912d331d9a44dde149db35/primat_cobaya/data/PRIMAT_Yp_DH_ErrorMC_100_2024.dat")
BEGIN = "-- BEGIN prepare_spline.py output"
END = "-- END prepare_spline.py output"
COLUMNS = {"dh": 6, "sigma": 7}
STANDARD = (("low", "0.0226"), ("high", "0.0228"))
DEFICIT = ("0.0222", "-0.25")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_table(path):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == DIGEST, f"{path} is not the pinned table from {URL}")
    grid = {}
    for line in data.decode().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        fields = line.split()
        require(len(fields) == 8, f"expected eight columns: {line!r}")
        node = Fraction(fields[0]), Fraction(fields[2])
        require(node not in grid, f"duplicate node {node}")
        grid[node] = {name: Fraction(fields[column]) for name, column in COLUMNS.items()}
    baryons, radiation = (sorted(set(axis)) for axis in zip(*grid))
    require((len(baryons), len(radiation)) == (52, 25), "unexpected axis lengths")
    require(len(grid) == len(baryons) * len(radiation), "missing nodes")
    return baryons, radiation, grid


def second_derivatives(x, f):
    """Nodal second derivatives of the not-a-knot cubic spline on unequal knots."""
    n = len(x)
    h = [x[i + 1] - x[i] for i in range(n - 1)]
    rows = [[Fraction(0)] * (n + 1) for _ in range(n)]
    # Equal third derivatives across the first and last interior knots.
    rows[0][0:3] = [-1 / h[0], 1 / h[0] + 1 / h[1], -1 / h[1]]
    rows[n - 1][n - 3:n] = [-1 / h[n - 3], 1 / h[n - 3] + 1 / h[n - 2], -1 / h[n - 2]]
    for i in range(1, n - 1):
        rows[i][i - 1:i + 2] = [h[i - 1], 2 * (h[i - 1] + h[i]), h[i]]
        rows[i][n] = 6 * ((f[i + 1] - f[i]) / h[i] - (f[i] - f[i - 1]) / h[i - 1])
    for col in range(n):
        pivot = next(r for r in range(col, n) if rows[r][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(n):
            if r != col and rows[r][col]:
                factor = rows[r][col] / rows[col][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    return [rows[i][n] / rows[i][i] for i in range(n)]


def segments(x, f):
    """Coefficients of each spline piece in the normalized coordinate t in [0, 1]."""
    m = second_derivatives(x, f)
    pieces = []
    for i in range(len(x) - 1):
        h2 = (x[i + 1] - x[i]) ** 2
        pieces.append((f[i], f[i + 1] - f[i] - h2 * (2 * m[i] + m[i + 1]) / 6,
                       h2 * m[i] / 2, h2 * (m[i + 1] - m[i]) / 6))
    verify(x, f, pieces)
    return pieces


def derivative(c, order, t):
    if order == 0:
        return c[0] + t * (c[1] + t * (c[2] + t * c[3]))
    if order == 1:
        return c[1] + t * (2 * c[2] + 3 * t * c[3])
    if order == 2:
        return 2 * c[2] + 6 * t * c[3]
    return 6 * c[3]


def verify(x, f, pieces):
    """Interpolation, C2 continuity and not-a-knot identities of the emitted pieces."""
    h = [x[i + 1] - x[i] for i in range(len(x) - 1)]
    for i, c in enumerate(pieces):
        require(derivative(c, 0, 0) == f[i] and derivative(c, 0, 1) == f[i + 1], f"node {i}")
    for i in range(len(pieces) - 1):
        left, right = pieces[i], pieces[i + 1]
        for order in (1, 2):
            require(derivative(left, order, 1) / h[i] ** order
                    == derivative(right, order, 0) / h[i + 1] ** order, f"C{order} at knot {i + 1}")
    for i in (0, len(pieces) - 2):
        require(derivative(pieces[i], 3, 0) / h[i] ** 3
                == derivative(pieces[i + 1], 3, 0) / h[i + 1] ** 3, f"not-a-knot at knot {i + 1}")


def row(grid, axis, fixed, column, along_baryons):
    return [grid[(v, fixed) if along_baryons else (fixed, v)][column] for v in axis]


def tensor_cell(baryons, radiation, grid, column, b0, n0):
    """Piece c[k][l] t^k u^l of the tensor spline on the cell with lower corner (b0, n0)."""
    i, j = baryons.index(b0), radiation.index(n0)
    along_b = [segments(baryons, row(grid, baryons, n, column, True))[i] for n in radiation]
    by_b_first = [segments(radiation, [c[k] for c in along_b])[j] for k in range(4)]
    along_n = [segments(radiation, row(grid, radiation, b, column, False))[j] for b in baryons]
    by_n_first = [segments(baryons, [c[l] for c in along_n])[i] for l in range(4)]
    require(all(by_b_first[k][l] == by_n_first[l][k] for k in range(4) for l in range(4)),
            "tensor product depends on axis order")
    for k, dt in enumerate((0, 1)):
        for l, du in enumerate((0, 1)):
            corner = sum(by_b_first[a][c] * dt**a * du**c for a in range(4) for c in range(4))
            require(corner == grid[baryons[i + k], radiation[j + l]][column], "cell corner")
    return by_b_first


def literal(q):
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator} / {q.denominator}"


def render(baryons, radiation, grid):
    lines = [BEGIN]
    zero = Fraction(0)
    for column in COLUMNS:
        pieces = segments(baryons, row(grid, baryons, zero, column, True))
        for name, start in STANDARD:
            c = pieces[baryons.index(Fraction(start))]
            lines.append(f"def standard_{column}_{name}(t) = cubic(t, {', '.join(map(literal, c))})")
    for column in COLUMNS:
        c = tensor_cell(baryons, radiation, grid, column, *map(Fraction, DEFICIT))
        lines.append(f"def deficit_{column}_piece(t, u) =\n    cubic(\n        t,")
        lines.extend(f"        cubic(u, {', '.join(map(literal, c[k]))}){',' if k < 3 else ''}" for k in range(4))
        lines.append("    )")
    lines.append(END)
    return "\n".join(lines)


def report(baryons, grid):
    """Second-derivative and residual diagnostics in unscaled D/H per unit Ombh2."""
    zero = Fraction(0)
    h = Fraction("0.0002")
    for column in COLUMNS:
        pieces = segments(baryons, row(grid, baryons, zero, column, True))
        for name, start in STANDARD:
            c = pieces[baryons.index(Fraction(start))]
            peak = max(abs(derivative(c, 2, t)) for t in (0, 1)) / h**2
            print(f"{column:5} {name:4} max |d2/db2| = {float(peak):.6g}  h^2 M / 8 = {float(peak * h**2 / 8):.4g}")
    c = segments(baryons, row(grid, baryons, zero, "dh", True))[baryons.index(Fraction("0.0226"))]
    print(f"spline - linear at (0.0227, 0): {float(derivative(c, 0, Fraction(1, 2)) - (c[0] + derivative(c, 0, 1)) / 2):.4g}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path, help=f"local copy of {URL}")
    parser.add_argument("--write", action="store_true", help="rewrite the generated block")
    args = parser.parse_args()
    baryons, radiation, grid = read_table(args.table)
    block = render(baryons, radiation, grid)
    text = MODULE.read_text()
    start, stop = text.index(BEGIN), text.index(END) + len(END)
    if args.write:
        MODULE.write_text(text[:start] + block + text[stop:])
    elif text[start:stop] != block:
        raise SystemExit(f"{MODULE.name} coefficients differ from the exact spline of the pinned table")
    report(baryons, grid)


if __name__ == "__main__":
    main()
