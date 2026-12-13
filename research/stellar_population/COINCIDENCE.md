# Can a shared calibration curve hide every stellar response?

Two explanations can yield exactly the same mean for **each star**.
The smallest error allowance that permits this depends sharply on
whether stars with equal assigned metallicities must really receive
the same correction.

In a proposed repeat of 2,662 measurements, at the positional
calibration shift of 0.048 mag and the printed field ranges, the
two explanations need at least 0.09571 mag of nonlinear calibration
freedom apiece to coincide. With the weaker shift of 0.0146 mag in
the alternative reduction, the threshold is only 0.002396 mag. These
numbers condition on the **exact fitted coordinates**. They measure a
property of a catalogue design. They give no evidence that the stars
have exactly equal chemical abundances or that either calibration
error is present.

## What is observed

Imagine remeasuring the same stellar populations and their host
distances without using the development residuals. Use an individual
[geometric modulus minus photometric modulus](BALANCE.md), one entry
per star. Hold the geometry, selection and assignment of all coordinates
fixed. The two samples reuse the following design information from the
[R22 release](README.md#sources-and-replay).

| Stars | Supernova hosts | Additional controls | Distinct abundance values | Host pairs sharing an abundance |
|---:|---|---|---:|---:|
| 1,027 | Nine targets and two screened controls | NGC 4258 and the 69 HST LMC stars | 948 | 4 |
| 2,662 | All 37 supernova hosts | Same | 2,534 | 38 |

The larger sample includes the smaller one. All 2,150 supernova-host
stars contribute to the old fit in both cases. Values $p_i$ and $z_i$
are the fitted log period relative to ten days and the assigned
metallicity in dex. The colour $k_i$ is the printed optical colour.
Use the exact FITS values for $p_i,z_i$ and hundredths of a magnitude
for $k_i$. The new experiment would still need an independent source
of geometric distances. No new stellar magnitude enters this calculation.

For a star $i$ in host $h$, take the conditional mean to be

$$
\alpha + \beta_p p_i+\beta_k k_i+\beta_z z_i + f(z_i) + e_h
+ \kappa_i g_h .
$$

Under the calibration rival $g=0$. Each explanation may freely fit
the intercept and three slopes, a common function with $|f(z)|\le H$
and host offsets $|e_h|\le B=0.003$ mag. Count the nonlinear error
separately from these other biases. Assume no restriction on the
function between measured points. Exact equality of all these means
makes the two experiments indistinguishable under the same additive
noise law, even as the noise tends to zero. A positive gap between
means alone says nothing about attainable power at finite precision.

For the force use the [broad population model](README.md#a-positive-prediction-through-the-signed-fit).
Every old and new $\kappa_i$ can vary independently in $[4.11,5.17]$.
The strengths $g_h=2.5\log_{10}(1+x_h)$ are nonnegative and
nonincreasing functions of one of 15 environmental fields. The Milky
Way, LMC and NGC 4258 are screened. We allow all values in each
published marginal field range, or enlarge its two half-widths by
$10673/10334$. These boxes have no established joint coverage.
Their endpoints constrain the ordering within an explanation.

## Why equal assignments matter

Suppose both explanations give the same means. Within NGC 4258,
subtract rows 2225 and 2380, then rows 2352 and 2374, using zero-based
FITS order. Each pair has identical $z$. The two period and colour
differences are linearly independent. Thus the period and colour
slopes must agree between explanations. This deduction uses zero
physical response in the anchor and a common host error.

Row 1173 in NGC 3583 and row 2471 in NGC 4258 also have exactly
the same $z$. Their remaining difference can absorb at most $4B$
through the four host offsets. In the earlier example with all nine
targets responding by about 0.013 mag, NGC 3583 alone therefore rules
out a calibration alias for **any** $H$. Other allowed patterns avoid
this obstruction. The thresholds below minimize over those patterns.

Write $a,b$ for the remaining rival-minus-force intercept and
abundance slope, and $d_h=e_{h,\rm force}-e_{h,\rm rival}$. At any
shared value $z$ one real number must belong to every interval

$$
[a+bz-2H,a+bz+2H], \qquad
[4.11g_h+d_h,5.17g_h+d_h]\quad\text{for each host present.}
$$

Here $|d_h|\le 2B$. This is also sufficient. Choose a point in the
intersection, split its difference from $a+bz$ equally with opposite
signs between the two curves, and recover the fresh stellar coefficients
from the second interval. A screened star has zero response. On a
line, intervals intersect exactly when every pair intersects. Testing
each host against the affine interval needs only its minimum and
maximum $z$. Testing host against host needs exactly the graph of
shared abundance values above.

## What it takes to hide the whole vector

The following brackets enclose the smallest possible $H$ in mag per
explanation at each fixed $C$. Both endpoints have outward margin.

| Old shift and covariance assignment | Field widths | 1,027 stars | 2,662 stars |
|---|---|---:|---:|
| Positional, 0.048 | Printed | (0.01511906, 0.01511907) | (0.09571389, 0.09571390) |
| Positional, 0.048 | Enlarged | (0.01506212, 0.01506213) | (0.08376750, 0.08376751) |
| q00, 0.0146 | Printed | (0.00061171, 0.00061172) | (0.00239569, 0.00239570) |
| q00, 0.0146 | Enlarged | (0.00051634, 0.00051635) | (0.00239569, 0.00239570) |

The q00 example uses the weights attaining the weakest
[continuous plotting-error sensitivity](../pantheon_screening/ATTACHMENT.md).
All eight numerical limits pass at that constructed point. The automatic
audit remains unresolved. Neither its assignment nor the physical
interpretation of the old shift has been established.

There are also one-sided results for the necessary lower bounds on $C$.
Across both widths, $C>0.0427$ in positional order requires
$H>0.01272492$ and $H>0.07113971$ respectively. Across the four alternative
host assignments, $C>0.01424$ requires $H>0.00035080$ and $H>0.00118739$.
These cover continuous ranges of shifts. They need no claim that either
limiting shift passes the primary checks.

## Certification

[The solver](coincidence.py) constrains $g_i\le g_j$ whenever host
$i$'s lower field endpoint is at least host $j$'s upper endpoint.
Equality at a touching point matters. Hosts forced above a screened
anchor also have zero response. To check a proposed witness explicitly,
choose each group's field in decreasing order of response, at its lower
endpoint or just above the previous group's maximum, whichever is
larger. The positive increment is the smallest positive gap between any
two distinct endpoints divided by one more than the object count. Check
every endpoint and ordering again. All witnesses have $g_h\le0.15$,
hence $x_h\le0.15$ because $1.15^{50}>10^3$.

At $H\le0.2$ the screened NGC 4258 range exceeds 0.20 dex with its upper
end within 0.02 dex of zero. Comparing the extremes gives $|b|\le4$
and $|a|\le0.486$. Every measured $|z|<0.4$, hence
$4.11g_h\le0.486+4(0.4)+0.4+0.006<4.11$. Each unmeasured host is
screened or has strength at most that of a measured target. Using
$|a|\le1$, $|b|\le4$ and $0\le g_h\le1$ for upper bounds loses no
feasible point in this range.

The old shift is $C=w^T P s$, where $s_i=\kappa_i g_{h(i)}$ in the
old population. Use the [certified influence calculation](README.md#certification-and-its-limits)
and choose the upper coefficient when the influence is positive and the
lower coefficient otherwise. Sum by host. The error in the whole
objective, including rounding and any sign ambiguity, is less than
$2\times10^{-12}$ mag for $0\le g_h\le1$.

At a fixed $H$ this gives a linear objective $v^Tx$ on
$Mx\le r,\ l\le x\le u$, with $x$ here denoting all free coordinates.
For any nonnegative prices $\lambda$ and $t=v-M^T\lambda$,

$$
v^T x \le \lambda^T r + \sum_i \max(l_i t_i,u_i t_i).
$$

HiGHS proposes multipliers. The program checks this bound with exact
rationals including every residual and adds the influence error. All
270 cases at the lower endpoints stay more than $10^{-10}$ mag below
the required $C$. At the eight upper endpoints a proposed active basis
is solved over rationals and tested against every inequality and star.
Each achieved shift exceeds the required one by more than $10^{-10}$
mag even after subtracting the influence error. Scale all strengths,
curve differences, host offsets and affine differences by the required
over achieved shift to reach exactly $C$. The scaling preserves the
order and strictly decreases any positive upper allowance.

## Reproduce

Use the [pinned inputs and compiler](README.md#sources-and-replay).
Run from this directory with a fresh output directory.

~~~sh
python -B -m unittest -v test_coincidence
work=$(mktemp -d)
python -B coincidence.py "$R22_INPUTS" "$PP_INPUTS" "$work" --source "$PLUMB_SOURCE"
python -B coincidence.py "$R22_INPUTS" "$PP_INPUTS" "$work" --source "$PLUMB_SOURCE" --replay
~~~

[The summary](coincidence.csv) identifies each attaining field. The
[native module](coincidence.plumb.in) checks the selected equalities,
rank, a contradiction at the cross-host tie, every externally bounded
shift rounded up to $10^{-10}$ mag, the number of cases at each proposed
height, and a refusal on division by a screened amplitude. It relies on
the external field and linear-program arguments. [Tests](test_coincidence.py)
also use a separate whitened QR solution and minimize $H$ directly.
The study compiler and Plumb 0.4.0 reproduce the same projection and
bound receipts. Neither check turns an exact catalogue coincidence
into a physical law.
