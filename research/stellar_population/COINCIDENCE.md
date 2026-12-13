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

Throughout this calculation both models evaluate their calibration
functions at the same underlying abundances. If the observations leave
room for [a separate nuisance fit under each model](AFFINE.md), even
affine functions can agree on the full 515-star design in a weak
example. The two questions require different nuisance assumptions.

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

## What survives uncertainty in the abundance assignments?

**The way the uncertainty is shared matters.** Here the old calibration
operator stays fixed. The proposed new stars have common true
coordinates $z'_i$ in the two competing explanations, including in
the linear term and the calibration curve. The answers below change
if the two models can assign different abundances to one star.

### The source of the equalities

[R22 Section 3.5, Eq. 9 and Appendix C](https://arxiv.org/pdf/2112.04510v3#page=21)
infer abundances in external hosts from strong emission lines in H II
regions and the stellar positions within their galaxies. The
calibration of the line ratios introduces a shared uncertainty. [One recovered loading per star](CALIBRATION.md) reproduces all
between-galaxy entries of the released covariance in the 38 external
hosts. The star-by-star assignments also depend on a fitted gradient in each
galaxy. A shared shift of the diagnostic scale and separate errors in
these gradients have different effects. R22 adopts a common LMC value
of $-0.29\pm0.02$ dex from spectroscopy (Section 4.3). The sample mean alone
does not determine each star's true abundance.

The [release checks](test_abundance_errors.py) find 46 shared FITS values
linking 38 pairs of distinct hosts. All 2,593 non-LMC values $z$ reproduce
bit for bit as

$$
\operatorname{binary32}\left(j/10^5+8.69-\operatorname{binary32}(8.69)\right),
\qquad j=\operatorname{round}(10^5 z).
$$

This reconstructs a numerical pattern, without identifying the original
writer. Rounding to Table 2 precision (0.01 dex) reproduces all 2,662
entries. There are 523 host pairs with at least one equal printed
number. Comparing literal strings instead gives 521 because the table
uses both `-0.00` and `0.00`. A common shift of 0.05 dex on all
external strong-line hosts preserves all 38
FITS links. Moving only NGC 4258 by 0.000005 dex removes all eight
of its links, including two of the four in the smaller design.

[Hoffmann et al. Section 5.3 and Table 8](https://arxiv.org/pdf/1607.08658#page=14)
give earlier host-gradient fits, including uncertainty in the NGC 4258
intercept. That older scale uses one value each for NGC 5917 and NGC
7250. The later FITS coordinates span 0.04912 and 0.07300 dex in those
same hosts. A single conversion of the earlier constants cannot recover
the later assignments. A calibrated uncertainty analysis needs the
updated gradients, their joint errors and variation of individual
stars around the gradients.

### A sharp stress test with bounded slope

Vary each fresh $z'_i$ by at most $D=0.015$ dex independently of other
stars, except that all 69 LMC stars retain their one assigned value.
This is a stipulated tolerance. We do not derive it from a reported
standard deviation. For **both sample sizes and both field widths**,
the minimum $H$ allowing equality of all stellar means is

| Case | Lower and upper bounds on $H$ in mag | Sufficient slope limit per curve in mag/dex |
|---|---:|---:|
| Positional $C=0.048$ | (0.00740157676, 0.00740157679) | 1 |
| q00 $C=0.0146$ | (0.00024995423, 0.00024995424) | 1/30 |

The lower bounds hold even for an arbitrary bounded function. The
witnesses satisfy $|f(z)-f(y)|\le K|z-y|$ with the displayed $K$ under
each hypothesis. They are adversarial assignments coupled to the
screening pattern. A different question is whether a common galaxy
gradient could produce these displacements.

**Lower bound.** Three screened LMC rows (3061, 3062, 3063) have
independent period and colour differences. Thus the corresponding
slopes must still agree. For every target, its highest assigned $z$
minus $D$ exceeds the LMC coordinate, and its lowest assigned $z$
plus $D$ is less than the highest NGC 4639 value minus $D$. Whatever
the perturbation, one can take convex averages of that host and of
screened controls with equal mean $z'$. The intercept and linear
abundance slope cancel. Equality of the star-by-star means would then
require $4.11g_h\le4B+4H$ for that host.

Every host that can respond is one of the nine targets or has strength
no larger than some target. Write $M$ for the largest old shift per
unit maximum strength. The upper old coefficient of each host is
positive, so summing over all eligible hosts bounds $M$. The potential
field at 0.4 Mpc attains the largest sum on 32 hosts. The old
influence calculation gives $4.74158880<M<4.74158881$ in positional order
and $4.61591115<M<4.61591116$ for q00. The latter upper endpoint covers
the other three remapped host assignments too. Thus

$$
H \ \ge\ H_*=\max\{0,\ 4.11 C/(4M)-B\}.
$$

**Construction.** Give the 32 hosts strength $C/M$, use the maximizing
old population and set every fresh coefficient to 4.11. The fresh
response is $A=4.11 C/M$ on 1,982 stars and zero on 680. In the
smaller sample the counts are 476 and 551. Set $u_i$ to one for a
responding star and zero otherwise, with $s_i=2u_i-1$. Give the rival
intercept $A/2$. Let the force and rival have host errors $-s_iB$ and
$+s_iB$ and curve values $-s_iH_*$ and $+s_iH_*$ respectively. Both
cases here have $H_*>0$. For every star,

$$
u_iA-s_i(B+H_*)=A/2+s_i(B+H_*).
$$

To realize those curve values, set
$z'_i=z_{\rm LMC}+D(2m_i+u_i)$ using the nearest allowed integer
$m_i$. This moves no point by more than $D$ and keeps the LMC fixed.
Interpolate linearly between alternating values on successive grid
points. The required slope magnitude is $2H_*/D$. The construction
uses 41 distinct abundances for the larger sample. It gives exact
equality of the entire mean vector, including every screened star.

With no slope limit even tiny host-wide shifts can have the same effect.
Add $j/2^{45}$ dex to each non-LMC host, with distinct integers
$j=1,\ldots,38$. The offsets are smaller than the $2^{-37}$-dex
coordinate grid and remove every cross-host tie. Interpolating a common
curve through the resulting values is then possible. Its slope can
be extremely large. Continuity by itself offers no protection.

The [calculation](abundance_errors.py) checks all 150 field, width and
weight assignments, including the upper and attaining old coefficients,
both sample memberships, the control hulls and the constructed curve.
[Plumb](abundance_errors.plumb.in) checks the selected anchor rank,
2,662 coordinate displacements, layer caps, heights, slope budgets
and equality for each response state. It relies on Python for field
ordering, grid construction, integer indexing and the dual fit argument.
No measurement of either the slope limit or a real stellar error is
implied.

## A common error in one galaxy is different

Does the construction survive an error shared by all the stars in a
host? Take the same two panels. Allow an unknown abundance offset
$\delta_h$ up to 0.015 dex in either direction for **each** host,
including the LMC. In this experiment a curve can have any height,
but its slope magnitude is bounded by $K$ mag/dex. It need only be
Lipschitz. Both explanations use the same true fresh abundances
$z'_i=z_i+\delta_h$. As before, each has its own function, affine
slopes and host errors up to $B=0.003$ mag. The old fit stays fixed.

At $K=1/30$ the two full vectors **cannot coincide**, even at the
weakest required old shift. Under equality, the old fit could hide
less than 0.013888 mag in positional order and less than 0.013520 mag
over the alternative assignments. The respective required shifts
exceed 0.0427 and 0.01424 mag. In contrast, the preceding individual
displacements at the same $K$ achieve exact equality for the 0.0146 mag
example. The distinction is the pattern of the permitted errors.

Write $\rho$ for the largest absolute difference between the two
conditional stellar means at corresponding rows. The [bounds](host_offsets.csv)
below apply across the 15 fields and both widths. Each lower limit on
$K$ is necessary for equality under common offsets. The lower limits
on $\rho$ instead impose $K=1/30$. The upper limits on the minimum
$\rho$ use example pairs at the two stated shifts.

| Old shift in mag | Required $K$, 1,027 stars | Required $K$, 2,662 stars | $\rho$ in mag, 1,027 stars | $\rho$ in mag, 2,662 stars |
|---|---:|---:|---:|---:|
| Positional floor 0.0427 | >2.75212 | >11.88576 | >0.01118326 | >0.01131448 |
| Alternative floor 0.01424 | >0.15983 | >0.69156 | >0.00021698 | >0.00022850 |
| Positional example 0.048 | >3.24333 | >14.00714 | (0.01330511, 0.014804) | (0.01344912, 0.014804) |
| q00 example 0.0146 | >0.19961 | >0.86741 | (0.00033866, 0.000500) | (0.00035534, 0.000500) |

The two floor rows use necessary bounds from the primary checks. They
make no assertion that equality at the stated floor passes. For the
example upper limits take the 32-host response above, zero abundance
errors and no nonlinear calibration term. Write $A=4.11C/W$ for the
common fresh brightening using the corresponding maximum old coefficient
$W$. Give the rival an intercept $A/2$. In responding hosts set the
force bias to $-B$ and the rival bias to $+B$. Reverse the signs in
screened hosts. Every absolute mean difference is $(A-4B)/2$.

### Why the bound holds between sampled values

Allow the additional stress $z'_i=z_i+\delta_h+\epsilon_i$, with
$|\epsilon_i|\le\eta\le0.015$ dex, keeping the LMC as a single atom.
There is no extra spread in the table above. This stress can represent
a bounded gradient error about a galaxy's offset without specifying
a radial law. No empirical error bound is inferred.

Differences within the LMC remove the common abundance and host
contributions. Each difference of two row discrepancies is bounded by
$2\rho$. Invert the two by two system from pairs (3095, 3110) and
(3095, 3125) for the period coefficient. Use (3061, 3123) and
(3111, 3123) for the colour coefficient. The differences in the two
models' slopes obey $|\Delta\beta_p|<2.17\rho$ and
$|\Delta\beta_k|<2.57\rho$ for positive $\rho$, with both differences
zero at equality. For NGC 4258 rows 2444 and 2523 the abundance
difference shrinks by at most 0.03 dex. The same subtraction then gives
$|\Delta\beta_z|\le 2K+13\rho$. This retains the slope uncertainty
when comparing nearly equal vectors.

For any measured host $h$ and screened control $j$, let
$t=\delta_h-\delta_j\in[-0.03,0.03]$. A star pair with assigned
abundance difference $x=z_j-z_h$ has signed true difference $t-x$
before adding the individual errors. Keep pairs satisfying
$2.17|\Delta p|+2.57|\Delta k|\le u$. If $t$ lies between consecutive
values $a,b$ of $x$, mix the two pairs with weights
$(b-t)/(b-a)$ and $(t-a)/(b-a)$. Their mean signed abundance
difference is zero. This removes the entire affine abundance slope.
The mean **absolute** difference is

$
2(t-a)(b-t)/(b-a)\ \le\ (b-a)/2 .
$

Thus only the two nonlinear functions pay for the gap, at $2K$ per dex.
Outside the hull the nearest endpoint pays $4K+13\rho$ per dex,
including the affine slope. Let $E$ be the greatest such exterior
distance over the allowed $t$, and let $d$ be the maximum of $2E$ and
half the largest adjacent gap intersecting the interval. The bound also
holds with just one available pair by using the exterior distance.
For every permitted relative shift,

$
4.11g_h\ \le\ 4B+2Kd+(2+u+13E)\rho+(4K+13\rho)\,2\eta .
$

The last term follows from the added displacement of either star.
The bound uses the lower response coefficient separately in each
pair. It needs no common response coefficient and no assumption on
which pair brackets the true shift. This is a proof about all the
rows. It does not prescribe choosing a pair from measured residuals.

[The calculation](host_offsets.py) tries several limits $u$ and each of
the four controls. A bound on $g_j$ also bounds $g_h$ whenever field
ordering forces $g_h\le g_j$. Every possibly active host is bounded
through at least one of the nine targets. Those nine each admit
$d<0.022$ and $2+u+13E<13$ simultaneously. For $K\le15$ with
$\rho=\eta=0$, or at $K=1/30$ with $\rho,\eta\le0.015$, the displayed
inequality therefore implies $g_h<1$, as needed for the old influence
error bound. These ranges contain all tested thresholds.

Multiply by the positive old coefficients and sum. With $M$ their
sum, and $D,R$ their weighted sums of $d,2+u+13E$, respectively,

$
4.11(C-2\times10^{-12})\ \le\
4BM+2KD+R\rho+(4K+13\rho)\,2\eta M.
$

Any choice of valid bounds proves an inequality. At zero discrepancy
choose the smallest $d$ for each host. For a finite discrepancy start
at $\rho=0$, derive a lower limit and select a new set of inequalities
at that limit until none improves it. Only the last set is needed to
check the bound. Round each aggregate upwards at $10^{-10}$. No
claim of sharpness follows from this optimization.

At $K=1/30$, even allowing residual errors about the host offsets,
exact coincidence in the q00 example requires $\eta>0.00360786$ dex
for the smaller panel and $\eta>0.00363597$ dex for the larger.
Over the alternative family at its lower limit the corresponding
requirements are 0.00240538 and 0.00243348 dex. In positional order
even $\eta=0.015$ is insufficient throughout the required range.
Retaining the product term in the last inequality, the discrepancy
at $C=0.048$ exceeds 0.00970878 and 0.00981235 mag respectively
even at this maximum scatter. For $C>0.0427$ the corresponding floors
are 0.00791079 and 0.00800520 mag. At $C=0.0146$ in q00 the alternating
grid above already gives agreement at this scatter with $\delta_h=0$.

These statements condition on using the **same true abundances** in
the two proposed models. If two fits can adopt different true host
offsets consistent with the data, the shared-coordinate separation
does not by itself distinguish those fits.

The [native checks](host_offsets.plumb.in) verify the anchor prices,
aggregate inequalities for all 420 cases and upper example arithmetic.
They rely on the external bracketing construction, the old projection
and field assignments. [The tests](test_host_offsets.py) also solve
the unaggregated programs over the individual host strengths.

An observed vector within $\eta_y$ magnitudes of each predicted vector
in every coordinate requires $2\eta_y\ge\rho$. This deterministic
separation does not give a probability of distinguishing the two
explanations in noisy data.

## Reproduce

Use the [pinned inputs and compiler](README.md#sources-and-replay).
Run from this directory with a fresh output directory.

~~~sh
python -B -m unittest -v test_coincidence test_abundance_errors test_host_offsets
work=$(mktemp -d)
for name in coincidence abundance_errors host_offsets
do
  python -B "$name.py" "$R22_INPUTS" "$PP_INPUTS" "$work/$name" --source "$PLUMB_SOURCE"
  python -B "$name.py" "$R22_INPUTS" "$PP_INPUTS" "$work/$name" --source "$PLUMB_SOURCE" --replay
done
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
