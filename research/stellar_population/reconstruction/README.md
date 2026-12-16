# Distance response from the original equations

Two fixed linear maps reproduce all 37 released `CEPH_DIST` entries and the
same constructed distance covariance. Their calibrator responses differ by
**5.96003 mmag**. With the printed R22 upper errors imposed on the maps
and all fitted host corrections positive, a second pair still differs by
**2.38684 mmag**. Both members of the second pair clear the working cut.
Within each pair the two distance covariances are identical. The covariance
can differ between pairs. None is a measurement of the production covariance.

A separate [diagonal test](DIAGONAL.md) examines a possible decomposition
of the statistical errors. Even allowing every printed-redshift tie, it
conflicts with the unmodified R22 noise in seven hosts.
An [independent two-host check](#can-we-impose-both-restrictions)
uses no plotting errors or stellar perturbation.

## Which calculation is available?

The historical inputs come from [DataRelease at c447f0f](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b).
A check of the repository history through [82af144](https://github.com/PantheonPlusSH0ES/DataRelease/compare/c447f0f...82af144)
on 2026-12-16 found no further edits to these files. The separate later
host compilation is outside this calculation.

| Stage | Available | What remains open |
| --- | --- | --- |
| R22 | [Equation files](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data), 2022-05-17. The example likelihood uses the joint data vector. The SN-free fit below is our restriction of it. | A build record showing which inputs and priors yielded the Pantheon+ host export. |
| Membership | [Table 2](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/table2.README), 2022-12-12. All 2,150 SN-host stars have distinct (host, ID) keys. Every host indicator and period matches the corresponding FITS row at input precision. | The FITS rows themselves lack star IDs. A key check against a printed catalogue cannot establish the pre-cut roster. |
| Selection | [R22 §6.1](https://arxiv.org/pdf/2112.04510v3#page=38) describes a host colour cut within 0.8 mag of the median and iterative removal of the worst global residual above 3.3 standard deviations. About 1.2% were clipped. | R22 offers the outliers on request. Reapplying cuts requires pre-selection photometry, rejected targets, the clipping sequence and a new uncertainty assessment, including artificial-star tests where appropriate. |
| Distances | [R22 Table 6(b), Fig. 16 and §5](https://arxiv.org/pdf/2112.04510v3#page=30) give SN-free means, errors and an image of their covariance. [Brout et al. Eq. 15 and Appendix C](https://doi.org/10.3847/1538-4357/ac8e04) attribute the host contribution to R22. | The image and the printed errors do not identify a keyed numerical decomposition of the Pantheon+ matrices. |
| Supernovae | [Files dated 2022-07-05](https://github.com/PantheonPlusSH0ES/DataRelease/commit/7fc680548d1ea9fe6ee983a89d8b5635bb5784a8). The [likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py) consumes distances and a combined covariance. | We found no keyed production stellar weights, distance-only covariance or command regenerating the 37 printed centres and the covariance insertion together in those inputs. |

[release.py](release.py) checks the hashes, attaches 42 events to 77
light curves via Table 6 and uses [the original aliases](../CROSSWALK.md).
The unsigned skew of each 1,701-row file is one, two and three units of
$10^{-8}$ mag² in respectively 209, 150 and 30 unordered pairs. The two
skew matrices agree exactly. We use the study's symmetric average,
retaining all rows and the released positional convention.

[direct.py](direct.py) isolates rows by their two SN columns in the
3,492-row design. It solves the remaining 3,138 equations in their original
coordinates by scaled normal equations. It uses the complete covariance
precision on the host incidence columns instead of reducing to the Schur
complement first. The [tests](test_direct.py) compare the result to the
[QR reconstruction](../CROSSWALK.md) only after the calculation. All 37
means, 703 independent covariance entries, 77 attachments and the
[operator table](../transfer/responses.csv) agree at file precision.
Of the R22 Table 6 entries, all 37 errors and 36 means fall within a
half-unit of the printed values. The N5643 fit is **0.000500450 mag**
above the printed value. This exceeds the rounding cell by just
0.000000450 mag. The Pantheon+ discrepancies are larger. Even allowing
one common offset leaves a 0.000509749 mag gap between print intervals.

## One scalar that would decide the cut

Use the [whitened notation](../transfer/README.md) and the historical
[stellar injection](../INJECTION.md). The fixed gain comes from the
retrospective target of 0.048 mag for the direct R22 projection. The
nonnegative input in the original magnitude rows denotes a decrease in
apparent stellar magnitude. Write $s$ for its whitened image.
Holding supernova magnitudes fixed, $z-s$ lowers the fitted distances by
$Qs$ and raises the inferred absolute supernova magnitude by $C=w^TQs$.
Changing the stellar model at fixed data uses the opposite sign in the
corrected stellar data vector. Never apply both operations.

Let $C_0=w^TQ_0s$, $\tau_0^2=w^TQ_0Q_0^Tw$ and let $\tau^2$ be the
**distance-only variance of this weighted mean** in the proposed reduction.
For $Q=Q_0+U$, the unknown response obeys

$$
 |C-C_0|=|w^T U r|\leq\|r\|\sqrt{\tau^2-\tau_0^2}.
$$

This follows by orthogonality and Cauchy–Schwarz. The saturating rank-one
direction also fits both full covariance budgets up to the joint maximum.
With positional weights $\|r\|=0.184283940$, $C_0=0.0480001744$ mag and
$\tau_0=0.0236785281$ mag. To fall below the working lower limit
$C_*=0.0451186849$ mag requires

$$
 \tau>\sqrt{\tau_0^2+[(C_0-C_*)/\|r\|]^2}
 = 0.0283753692\ {\rm mag}.
$$

Equality touches the cut. The higher side of the allowed interval stays
below the upper cut. At fixed background a reliable upper bound on this
one standard error could settle the pass question in the assumed linear
class. A larger error alone does not determine the actual signed response.
The example with opposite decisions has $\tau=0.0286734501$ mag.

## How much ambiguity survives tighter errors?

Write $v_i$ for the **square** of the printed R22 standard error plus
half a print step, $v_i=(\sigma_{i,\mathrm{print}}+0.0005\ {\rm mag})^2$.
As in the [variance test](../transfer/STRUCTURE.md), set
$b_i=\sqrt{v_i-(Q_0Q_0^T)_{ii}}$ and $a_0=Q_0s$. For a pair
$Q_\pm=Q_0\pm t r^T/\|r\|$, the two corrections are $a_0\pm t\|r\|$
and their common extra covariance is $tt^T$.

* All 37 host weights are positive, although five individual curve weights
  are negative. The box extremes $t_i=b_i$ attain both endpoints within
  both full covariance budgets.
* With nonnegative fitted shifts, each coordinate is at least
  $\max(0,a_{0i}-b_i\|r\|)$. Taking
  $t_i=\min(b_i,a_{0i}/\|r\|)$ attains this floor simultaneously, with
  eight zero shifts. Its weighted sum is **0.0467439448 mag**.
* Scaling this last direction by 0.95 gives a strictly positive pair
  inside the variance limits. The table reports this witness, without
  claiming maximal pair separation under positivity.

| Premises at the same background | Lower and upper responses (mag) | Difference (mmag) | Calibration scores |
| --- | --- | ---: | --- |
| Both full budgets, extremes | 0.044863317, 0.051137032 | 6.273715 | 9.05097, 7.84052 |
| Original interior pair | 0.045020160, 0.050980189 | 5.960029 | 9.01965, 7.86972 |
| R22 upper errors, extremes | 0.046581260, 0.049419089 | 2.837829 | 8.71087, 8.16334 |
| R22 upper errors, strictly positive pair | 0.046806756, 0.049193593 | 2.386836 | 8.66671, 8.20620 |

Each interior construction passes full residual Cholesky checks in both
matrices. The tests deliberately break a design column, the fitted centre,
the common covariance and a noise budget separately. A constant shift
within each host always gives the same response. These are floating-point
checks of analytic constructions. The maps were chosen after seeing the
data. Their equality of covariance holds for the **frozen coefficients**,
without accounting for repeated selection of a map from new data.

For this one perturbation, a production refit with and without the change
would supply the scalar $w^T\Delta d$ directly with a declared sign.
A keyed row $w^TQ$ suffices for arbitrary small fixed-membership perturbations
under the same linear model. Predictions for other weights require more
of $Q$. Membership changes require refitting the selection and nuisance
model and checking the revised covariance.

## Can we impose both restrictions?

**No, for this noise and design.** Consider the sum of the distance
moduli of M101 (SN 2011fe, rows 0 and 1) and NGC 3447 (SN 2012ht,
rows 19 and 20). These are the complete groups at redshifts 0.00122
and 0.00465. Every one of the four cross entries in either direction
in STATONLY reads 0.00027531 mag². No permutation within printed
redshift ties changes this fact.

Suppose the two distance-only standard errors are at most 0.0415 and
0.0345 mag, from R22 Table 6(b) with the half-step allowance. Suppose
also that the lift of the distance covariance leaves a **nonnegative**
statistical cross entry for this pair. This covers assigning all of
that entry to distance. Even allowing half a unit on the last printed
place, the variance of the sum could then be at most

$$0.0415^2+0.0345^2+2(0.000275315)=0.00346313\ {\rm mag}^2.$$

In the unmodified R22 model **every linear unbiased estimate** of this
sum has variance greater than **0.00349482 mag²**. The direct GLS value
is 0.003494827558 mag². Thus if the two error caps apply, the remaining
statistical cross entry would have to be below $-0.00001584$ mag².
A positive semidefinite remainder can have a negative off-diagonal.
The capped example above allows this. This test rules out combining
the caps with the [cross-host attribution](../transfer/STRUCTURE.md),
without choosing an alternative production model. We selected this pair
after comparing host pairs. This deterministic incompatibility has no
sampling significance.

### Certificate for the sum

Here use the original design and covariance $X,V$, and a 45-vector $h$
selecting the two host columns with unit coefficients. Rescale the
equations by a diagonal matrix $D$ of powers of two and set $Z=DX$.
For $n=3138$ use

$$N=2^{-32}\{\operatorname{round}(2^{32}DVD^T)-nI\}.$$

The symmetric rounding error has absolute row sums bounded by half
the subtracted diagonal. Thus $DVD^T\succeq N$. An integer Gram factor
$J$ gives $N-2^{-48}JJ^T$ with diagonal minus absolute off-diagonal
row sum above 0.0018756. Consequently $N\succeq\delta I$ for
$\delta=1/1024$.

For any $l$ with $Z^Tl=h$, and any proposed $a,b$, put $e=Za-Nb$.
Completing the square in $l-N^{-1}Za$ gives

$$
l^TDVD^Tl\ \ge\ l^TNl\ \ge\
2h^Ta-b^TNb-2b^Te-e^Te/\delta.
$$

[The calculation](host_sum.py) obtains trial factors and vectors in
floating point. It verifies the power-of-two scalings, Gram product,
integer overflow limits and four terms using integer arithmetic on the
original FITS values. The [Plumb check](host_sum.plumb.in) uses outward
rounding of those four terms, checks the lower and upper bounds, rejects
their compatibility and refuses a zero eigenvalue floor. The matrix
argument and its application to the released inputs are external.

## Where Plumb makes the decision

Start with the same [observed calibrator and cut](referee.plumb) throughout.
Run the [two partial theories](injection.plumb) through discovery. For
`force` the path through [the calibration relation](ladder.plumb) needs
both a physical response (stellar brightening) and a measurement response
(how the ladder fit moves). Supplying the brightening in `brighter`
leaves just `distance_fit` on that path. Neither theory receives a score.
The audit records `missing_bridge`. Discovery itself evaluates no data.

The [conditional alternatives](operators.plumb) supply explicit projections
of the operators onto this particular pattern. Plumb computes the signed
weighted shifts from the [37 keyed rows](data/weights.csv), tests the
[variance and sign restrictions](checks.plumb) and compares all six
predictions in `numerical`. In `response` even the successful `upper`
example leaves the original production questions open. A conditional
score cannot decide which calculation produced the published table.

As a separate check, [the staged equations](rows.plumb.in) recompute
the stellar law from the period of every affected star and project it
through the fitted and residual directions. Use the original numerical
unit of each FITS equation. Let $b=w^TQ_0$ and let $u$ be the unit
residual covector in those coordinates. Plumb checks the weighted centre,
$uy=0$, $bVb^T$, $uVu^T=1$ and both vanishing cross terms at the stated
precision. [The direct solve](direct.py), the covariance multiplications
in [equations.py](equations.py) and full matrix definiteness remain
external. A temporary control adds 0.001 mag to the first star. The
lock refuses it. After relocking only that copy, the check on the
unchanged centre fails and the other four still hold.

The two [full audits](../transfer/response.plumb) use the same original
scalar projections, rounded there to 12 decimals. [The independent
calculation](blocks.py) checks all eight scores, the signed
calibration–shape covariance and the separate joint diagnostic against
the standard library inputs. Both audits give identical results for
the seven other cuts. The shape score is 39.999917375 against 40.
Adaptive integration of the late distances at this point gives
39.999917397. This is a numerical cross-check at the stated point only.
The age score is 0.173507523 at zero deterministic displacement or
zero when profiled over its separate bound. The joint comparison adds
no ninth cut.

## Hold the stellar maps fixed and change the supernova axes

The [forward assignment](../../pantheon_axes/README.md#reconstruction-from-survey-keys)
permutes both axes of each entire 1,701-row matrix. It leaves the
stellar law, injection strength, fitted maps and all 37 signed host
responses unchanged. Recompute the calibrator weights and the whole
20-bin supernova projection, including its signed cross-covariance.
The original interior pair remains feasible. For its common distance
covariance the smallest slack eigenvalues in host coordinates are
0.0002550953 and 0.0006163842 mag² for STATONLY and STAT+SYS.

| Assignment and point | Corrections (mag) | Ladder scores | Shape score | Failed cuts |
| --- | --- | --- | ---: | --- |
| Positional, original | 0.045020160, 0.050980189 | 9.01965, 7.86972 | 39.999917 | Ladder for lower only |
| Forward, original | 0.043143733, 0.049324304 | 8.65120, 7.47234 | 40.881308 | Shape for both |
| Forward, second | 0.043143733, 0.049324304 | 8.80931, 7.61933 | 39.999978 | None |

The **6.18057 mmag** separation under the forward assignment survives
the change of background. The second point uses the
[alternative background witness](../background/README.md) with the
two new shifts. The exact coordinates of both points are in
[blocks.py](blocks.py) and [order_sensitivity.py](order_sensitivity.py).
Repeating the extremisation with the forward budgets gives
[0.043063287, 0.049404749] mag or [0.044820511, 0.047647525] with
the printed-error caps. At the second point even the two unrestricted
endpoints pass all eight cuts. The ladder score is convex in the scalar
correction and the other seven scores are constant there. Hence the
whole interval passes at that one point. None of these fits identifies
the historical order.

For each of eight comparisons Plumb [checks both signed sums](ordered_check.plumb.in)
exactly on a 37-row decimal table. The [same function](ordered_transfer.plumb.in)
then enters two [full audits](ordered.plumb.in) against the appropriate
locked library. Candidate modules cannot introduce measurement tables.
The projection check and both audits share a workspace lock. Every
decision is checked against independent scores using unrounded transfers.
Each pair agrees on all seven non-ladder cuts, including the shape failure.

## Test the same maps on all 77 calibrators

The calibration and 20-bin shape reduction retains 21 coordinates. Are
the two stellar maps also distinguished by the 76 calibrator contrasts
that it omits? For the period-dependent injection and original point,
the omitted scores differ by only **0.07789**. Most of the difference
in the joint supernova score comes from the retained coordinates.

| Map at the original point, positional order | Retained 21 | Conditional 76 | Direct 97 |
| --- | ---: | ---: | ---: |
| Lower | 47.95423 | 55.75877 | 103.71300 |
| Upper | 46.87428 | 55.68088 | 102.55516 |

For each of the eight pairs above, [contrasts.py](contrasts.py) checks
the same 37 signed projections used by the scalar comparison and the
host identity on each light curve. A new [Plumb comparison](contrasts.plumb.in)
uses one locked observation per assignment, with the host index as a
coordinate. The stellar changes enter the theory. Plumb evaluates the
full 97-coordinate Gaussian score with the signed cross block and no
extra acceptance cut. Python checks equality with the retained score
plus the [conditional contrast score](../../stellar_joint/README.md#the-factorization)
for all 16 predictions. The old constant-within-host examples use
different parameters. Neither comparison recovers the other 1,278
shape contrasts or the production transfer.

## Replay

Use the historical [input directories](../CROSSWALK.md#replay) including
[the field table](../README.md#sources-and-replay). No prospective data
or training runs enter.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B direct.py "$R22_INPUTS" "$PP_INPUTS"
python -B -m unittest -v test_direct test_host_sum
python -B host_sum.py "$PLUMB" "$R22_INPUTS" "$PP_INPUTS" "$NEW-sum"
"$PLUMB" --offline discover injection.plumb --include-workspace --scope response --theory force
"$PLUMB" --offline discover injection.plumb --include-workspace --scope response --theory brighter
python -B verify.py "$PLUMB" "$STD" "$R22_INPUTS" "$PP_INPUTS" "$NEW"
python -B verify.py "$PLUMB" "$STD" "$R22_INPUTS" "$PP_INPUTS" "$NEW" --replay
~~~

Here `PLUMB` is the binary built from `2c57ef83`, `STD` is its `std/`
directory and `NEW` is an absent directory outside the checkout. The
first run writes 14 receipts. The second regenerates projection inputs
and replays those receipts with the same executable. It also repeats
the negative controls. Use Python with NumPy, SciPy and Astropy.

For the order comparison, first run the [indexed projection](../../pantheon_impact/README.md#replay-on-the-indexed-standard-library).
It also works in projection-only mode. Use a fresh output directory.

~~~sh
MAPPED="$work/impact/new/mapped/std"
python -B order_sensitivity.py "$PLUMB" "$STD" "$MAPPED" "$R22_INPUTS" "$PP_INPUTS" "$work/orders"
python -B order_sensitivity.py "$PLUMB" "$STD" "$MAPPED" "$R22_INPUTS" "$PP_INPUTS" "$work/orders" --replay
python -B -m unittest -v test_contrasts
python -B contrasts.py "$PLUMB" "$PLUMB_SOURCE" "$MAPPED" "$R22_INPUTS" "$PP_INPUTS" "$work/orders" "$work/contrasts"
python -B contrasts.py "$PLUMB" "$PLUMB_SOURCE" "$MAPPED" "$R22_INPUTS" "$PP_INPUTS" "$work/orders" "$work/contrasts" --replay
~~~

Here `PLUMB_SOURCE` is the source checkout containing `STD`. The 24
receipts for the order comparison and eight further receipts for the
97-coordinate comparisons are separate from the 246 archived primary
audits. The latter comparison exports all 16 rows to `contrasts.csv`
in the new contrasts directory.
