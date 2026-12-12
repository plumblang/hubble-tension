# How much could the DESI distance ratios move?

At each fixed cosmology, let the 13 predicted ratios change from $p_i=D_i/r_d$
to $p_i(1+u_i)$ with $|u_i|\le e$. Keep the observed vector, released covariance
and **one shared** drag radius in its original backend interval. The table brackets
the first crossing of the [conditional DESI cut](../../baseline/conditional_desi.plumb)
on a grid spaced by $10^{-7}$ percentage points. At the safe step **every** shift
clears $\chi^2\le25$. At the next step the displayed signs give a counterexample,
with $u_i=+e$ or $-e$ in release order.

| Fixed point | Safe $e$ | Next $e$ | Failing $r_d$ (Mpc) | Signs | Lower bound on failing $\chi^2$ |
|---|---:|---:|---:|---|---:|
| [Jhaveri EDE](../../analyses/early_dark_energy/scalar_point.plumb) | 0.5922392% | 0.5922393% | 142.4787535 | `--+++++++--++` | 25.000002706375 |
| [ACT signed radiation](../../analyses/extra_radiation/signed_ruler.plumb) | 0.3137170% | 0.3137171% | 149.6440000 | `+-+++++++--++` | 25.000000144450 |
| [ACT electron mass](../../analyses/varying_electron_mass/drag_point.plumb) | 0.7143936% | 0.7143937% | 146.0568465 | `--++++-+---++` | 25.000002374812 |
| [Matched CAMB ΛCDM](../../baseline/matched_lcdm_ruler.plumb) | 0.0518473% | 0.0518474% | 147.1640000 | `+++++++++--++` | 25.000001226751 |

[All endpoint bounds](results.csv) include the unshifted scores and both grid
steps at **both** ruler endpoints. A single adverse direction suffices to break the
guarantee. Other directions can still pass. The control is the CMB-fit CAMB
point, distinct from the study's BAO-inclusive baseline.

These are conditional sensitivity limits. There is no estimate here of a physical
template bias, no calibration using survey mocks and no claim that any sign
pattern is physically realized. The template, flat matter-plus-Λ geometry and GL8
premises remain open. The bounds apply to the stated quadrature expression only.
They exclude errors relative to continuous integration or full solver distances,
changes in covariance and variation across a model's parameter box. These points
use overlapping data. This calculation neither supplies independent observations
nor changes the study verdicts. See [the fit and solver conventions](../09-spectral-points.md).

## Reproduce offline

Use Python 3.11 or later with the standard library. Run from the Hubble repository
root. Set `raw` to the directory containing the two pinned DESI text files.
The default Plumb standard library is `../plumb/std`. For another checkout pass
`--std /path/to/plumb/std` to each command.

```sh
raw=.cache/upstream
python3 -B research/desi_transfer/check_transfer.py "$raw" --check
python3 -B research/desi_transfer/controls.py "$raw"
```

With the study's Plumb executable, also replay all 24 fixed witnesses natively.

```sh
python3 -B research/desi_transfer/controls.py "$raw" --plumb plumb
```

This optional check instantiates [the Plumb corner template](corner.plumb.in)
in a temporary module beside the verifier, runs `plumb check --offline`, then
removes the module. Each comparison must use the original receipt's DESI
inputs and give the expected disposition. Its Gaussian χ² interval must fit
inside the printed bounds. This checks individual witnesses. The independent
corner search below establishes the worst case across the box.

If the release files are absent, this optional preparation fetches only those
two files using the [study's upstream pins](../../scripts/fetch_upstream.py).

```sh
python3 -B - "$raw" <<'PY'
import sys
from pathlib import Path
from scripts.fetch_upstream import BAO, FILES, fetch

directory = Path(sys.argv[1])
directory.mkdir(parents=True, exist_ok=True)
for host, path, digest in FILES:
    if path.startswith(BAO):
        fetch(directory, host, path, digest)
PY
```

The [verifier](check_transfer.py) pins the two source locks and verifies each
used module and data file against them. Reference revisions are
[Hubble c531ceb3](https://github.com/plumblang/hubble-tension/tree/c531ceb3a3f682ce32c9d2afaaea85eba7da238a)
and [Plumb 412b2371](https://github.com/plumblang/plumb/tree/412b237109443f2d93423296a6dc373ca166a3dd/std).
It checks the input and scientific body hashes in the four
[native receipts](../boltzmann_points/receipts), recomputes their attempt IDs,
and uses each solver's printed value plus or minus the **sum** of its declared
and print errors. It requires exact agreement with the native ruler box and
checks the zero-shift endpoint scores against the native χ² enclosure. Solver
executables are not rerun. The search uses no precomputed shifts or signs.
`--check` compares the completed output with the CSV byte for byte.

## Why the endpoint calculation suffices

The [DESI DR2 ALL_GCcomb release](https://github.com/CobayaSampler/bao_data/tree/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2)
gives BGS $D_V$, then $D_M,D_H$ for LRG1, LRG2, LRG3+ELG1, ELG2 and QSO,
then **$D_H,D_M$** for Lyα at $z=2.33$, all divided by $r_d$. The verifier
compares every coordinate, role, value and all 169 covariance entries with
Plumb's locked artifacts. Both Lyα dilation errors are already included.
The additional deterministic shifts contribute no variance.

For fixed shifts the residual $x_i=D_i(1+u_i)/r_d-y_i$ is affine in $1/r_d$.
For fixed $r_d$ it is affine in the shifts. Positive definite $C$ makes
$x^T C^{-1}x$ convex in each of these arguments separately. Thus its maximum
occurs at a common ruler endpoint and a shift corner. The release has one
singleton and six correlated pairs with zero covariance between blocks. At each
endpoint, sum the larger singleton score and the largest of four scores for
each pair. For a pair with residuals $x,y$ and covariance entries $a,b,d$
in upper-triangle order, the score is
$x^2/a + a(y-bx/a)^2/(ad-b^2)$. Take the larger **total** across the endpoints.
The maximum is nondecreasing with $e$ because the boxes are nested.

The Python calculation independently evaluates the locked Plumb distance
formulas, using the GL8 table as written, the CAMB points' explicit neutrino
densities and the CLASS points' `flrw_massive_nu(1)`. All arithmetic uses
rationals. Consecutive alternating sums in Machin's formula enclose π. Integer
power inequalities enclose square and cube roots on a $10^{-30}$ grid.
Positive GL8 weights preserve the bounds as $1/E$ decreases with matter density.
The verifier requires separated corner scores at positive shifts and refuses
a grid decision if the score enclosure overlaps 25. Printed χ² bounds round
outward to 12 decimal places. The [controls](controls.py) separately invert
the full matrix and enumerate all 8,192 sign patterns at both nonzero steps
and both ruler endpoints using the rational midpoints of the distance enclosures.
They also test directed rounding and refusal of altered inputs and ambiguous
threshold decisions. The interval calculation supplies the guarantee.
