# One crossing per star or a mean over crossings?

Three Cepheids in NGC 5643 force different predictions for individual
stars and for population means. Suppose each Cepheid is on **one** of
two instability-strip crossings at its measured period. At least one
of the three must differ by over **2.406197 millimagnitudes** (mmag)
from a fixed 62.555 mmag calibration step. Allowing the mean response
to interpolate between crossings brings *all 515 stars* within
**0.0715243 mmag** of that same step.

These are limits on expected brightening at fixed periods and on a
particular rival. No individual crossing or new physical effect has
been measured. The examples use the development design and are
deliberately adverse. A population mean is appropriate for an ensemble
under specified mixture probabilities. A repeatedly observed star on
one crossing does not alternate between the two responses on demand.

## The comparison

Retain the [central field](../central/README.md) with one enhancement
$x$ in all 28 responding galaxies. Use the [R22 fit and Pantheon+
positional projection](../crowding/README.md#what-the-existing-observations-say)
with their original weights, periods, composition, selection and
covariance. Refit the 45 non-supernova parameters. Both explanations
must transfer +0.048 mag through this particular linear prescription.
The response of the production distance estimator [remains open](../transfer/README.md).

Let $t$ be the signed weights on the 3,138 equations and $f_i$ equal one
on the 1,555 responding Cepheids and zero elsewhere. Compare $f_i g k_i$
with $f_i s$, both in mag, with

$$
g=2.5\log_{10}(1+x)=\frac{0.048}{\sum_i t_i f_i k_i},
\qquad s=\frac{0.048}{\sum_i t_i f_i}.
$$

For period coordinate $p_i=\log_{10}(P_i/10\,\mathrm{d})$ take
$k_{ij}=0.65+B_j(10^{0.7705+0.2754p_i})$ for crossings $j=2,3$.
Use the [mass proxy](https://arxiv.org/pdf/2512.14814v1#page=6)
and linear interpolation of the [tabulated tracks](https://arxiv.org/pdf/1907.03775v3#page=8)
from 5 to 13 solar masses. These choices are conditional. Assignment
to the initial field and membership are held fixed. The normalization
can change $x$ between examples. It cannot change $x$ between active
hosts in one example.

Minimize the **largest absolute difference per star** over the indicated
sample. We allow no additional offsets in this first calculation.
The lower bound holds for all assignments in the stated family. Each
upper bound is attained or bettered by a specific common-strength
example with the old transfer.

| Sample | Admissible coefficients | Lower bound (mmag) | Upper bound (mmag) |
|---|---|---:|---:|
| 515 stars | One of the two crossings per star | 2.406197 | 2.406210 |
| 515 stars | Any mean between crossings | 0.0715242 | 0.0715243 |
| All 1,555 responding stars | Any mean between crossings | 0.3316397 | 0.3316398 |

The bounds refer to single-star differences. A mean over a galaxy
or the signed panel can be smaller through cancellation. None is the
[hidden contribution to the old fit](../crowding/README.md).

## Why just three stars suffice for a lower bound

The [archive links](../../stellar_reductions/survey/membership.csv)
identify all three by R22 equation number and ID.

| Star | Equation, zero-based | ID | Printed period (days) | Second | Third |
|---|---:|---:|---:|---:|---:|
| A | 1732 | 266712 | 103.5 | 4.42893201 | 4.30545084 |
| B | 1851 | 298924 | 46.44 | 4.83029183 | 4.11021887 |
| C | 1852 | 299011 | 18.70 | 5.09951368 | 4.43907157 |

If one coefficient is at most $a$ and another at least $b>a$, then
a uniform error bound $E$ requires $ga\ge s-E$ and $gb\le s+E$.
Eliminating $g$ gives $E\ge s(b-a)/(a+b)$.

* If B is on the third crossing, use B's low coefficient and C's
  smaller possible coefficient. If B is on the second crossing, use
  A's larger coefficient and B's high coefficient. The weaker of
  these two inequalities gives the individual floor.
* For means use A's maximum and C's minimum. These endpoints also
  give the smallest upper and largest lower endpoint among the 476
  responding panel stars. Across all 1,555 the extremal rows become
  480 in NGC 1448 and 1595 in NGC 5584. The ordering of the two tracks
  can reverse. Take a minimum and maximum at each star.

The [construction](../crossing_rows.py) puts every panel star on the
third crossing. Among the other responding stars it changes 33 to the
second, taking positive increments of the original signed calibration
in decreasing order without overshooting the target set by B and C.
Refit $g$ from the resulting response. For the two mean examples clamp
a common coefficient of 4.4339195405 or 4.4163868081 respectively to
each closed interval between the tracks. This is one function of period
per example. Whether an actual stellar population can supply either
function remains unestablished.

## The selection example survives

Multiplying each endpoint by its signed $t_i$ **before** taking the
maximum or minimum gives a denominator between 3.16403656 and
3.72770707. Hence $0.01287654829 < g < 0.015170495$ mag. With
$4.11\le k_i\le5.17$ these bounds imply the same 512 retained IDs
for **every** allocation at the hypothetical 26.57 mag cut after
brightening as for the 26.61 mag cut before calibration. This includes
the 0.005 mag printing allowance. A, B and C all stay. The 515-star
bounds therefore also hold on these matched 512 stars when the original
normalization stays fixed. The [real survey](../survey/README.md)
used optical discovery. The example confers no completeness estimate.

## A test that cancels the galaxy distance

Consider repeat estimates of individual brightening relative to a
fixed force-free period, luminosity and colour relation. Use the two
directed differences C minus B and B minus A. Each cancels a common
galaxy offset. At least one must reach **4.2344876 mmag** for a single
crossing per star by the two cases for B and the lower bound on $g$.
The raw magnitudes themselves have different intrinsic luminosities.

All three positions have at least 16 candidate infrared frames with a
0.5 arcsec inset. All three share the same extreme inverse sensitivities.
Under the [F160W template](../survey/README.md) the largest within-host
change in a pair is $2.5\log_{10}(19494978/19469945)$ mag, below
1.395062 mmag. Allow arbitrary normalized nonnegative weights and
either sign of a multiplier up to one in each model. The separation
of at least one pair remains above **1.4443638 mmag**. This bound says
nothing about an arbitrary star-specific error.

Test both contrasts against their upper calibration means at one-sided
size 0.0025 each. The union bound controls the combined size at 0.005
despite sharing B. Independent Gaussian errors of 0.2497 mmag per star,
including prediction errors, would suffice for 90% power since
$(z_{0.9975}+z_{0.9})\sqrt{2}\,\sigma$ is smaller than the residual gap.
The corresponding historical *pair* standard deviations are **708.195
and 529.636 mmag** from the actual principal covariance. A common-mode
cancellation alone leaves this design far short of a usable experiment.

## What if the slopes are fitted?

Use the 30 screened NGC 4639 stars to remove a common linear period
and abundance response from each contrast. The two explanations can
use different fitted coefficients. Within each explanation these
coefficients must be shared by NGC 5643 and NGC 4639.

Write $Q$ for the 30 rows $(1,p_i,Z_i)$ in the control, using the
released R22 design columns 38, 41 and 43, zero-based. For a target
pair $i,j$ let $d=(0,p_i-p_j,Z_i-Z_j)^T$. Add the weighted control
measurements with

$$
w=-Q(Q^T Q)^{-1}d.
$$

The [construction](../crossing_controls.py) uses exact rational values of
the stored covariates. This is the minimum Euclidean norm solution to
$Q^T w=-d$. The [Plumb checks](controls.plumb.in) verify both signed
differences, cancellation of each galaxy's zero point and of both
shared slopes, and bounds on the weights. The controls have no stellar
response under the central field. A change to the field, covariates or
catalogue requires renewed checks.

| Target difference | Sum of absolute control weights | Squared norm including targets | Historical standard deviation (mmag) |
|---|---:|---:|---:|
| C minus B | 2.264221 | 2.233419 | 747.618 |
| B minus A | 1.991239 | 2.180976 | 570.033 |

All 30 controls share F160W extrema with ratio $19371355/19371352$.
Their width $D_c$ is below 0.00016815 mmag. The constant part cancels,
so for each model the maximum control contribution is half the width
times $\sum |w|$. Including both models gives a residual gap exceeding
$4.2344876 - 2(1.3950619) - 2.265 D_c >$ **1.44398 mmag** in at least
one contrast. If an additional deterministic calibration error per
star per model is bounded by $B$ mmag, subtract $2(4.265)B$ from this
guarantee. At zero extra bias the same two-test rule is sufficient at
0.236 mmag independent Gaussian error per star. The historical noise
includes the control penalty and correlations. Even perfect geometry
does not supply this precision.

**An explicit failure with independent slopes.** Keep the old transfer
and take the original all-second-crossing assignment. In the repeat,
give the calibration rival an independent intercept and slope in NGC 5643.
Absorb the field step and the earliest sensitivity offset into the
intercept. Take $69.56-11.744p_i$ mmag. The additional amounts needed
to match A, B and C are about 0.012, 1.147 and 0.012 mmag respectively.
Each lies strictly inside the 1.395062 mmag drift interval. A convex
combination of each star's two limiting exposures therefore matches
all three means. Leave the screened controls unchanged. This counterexample
matches the two controlled contrasts only. It implies no match on
other target stars, and no evidence that these weights were used.

## What if all the equations are retained?

For one fresh Gaussian repeat with R22 covariance $V$, the most powerful
size-0.005 test of *two specified means* has power
$\Phi(\sqrt{\delta^T V^{-1}\delta}-z_{0.995})$. Even granting exact
nuisance parameters, one admissible pair bounds the guaranteed power
of any test over a family containing that pair. The calculation assumes
the same covariance under both explanations. Latent crossing scatter
or independent crossing classifications would require another model.

| Assignment | $x$ | Panel gap (mmag) | Distance, known parameters | After 45-parameter refit | Power ceiling, known parameters |
|---|---:|---:|---:|---:|---:|
| Individual construction | 0.013570 | −0.889 | 0.27419 | 0.25476 | 1.0680% |
| Mean optimized on panel | 0.013079 | −0.00124 | 0.00370 | 0.00365 | 0.5055% |
| Mean optimized across all hosts | 0.013131 | +0.00720 | 0.00398 | 0.00396 | 0.5060% |
| All on the third crossing | 0.013893 | +0.571 | 0.11055 | 0.10586 | 0.6847% |

The last row needs no tuned allocation. It alone caps guaranteed power
at 0.6847% for the individual family if that assignment is allowed.
The maximum-difference objective and Gaussian power optimize different
quantities. This test allows a whole-host calibration step. The
[background-only test](../crowding/README.md) excludes that step by
assumption and can have much higher power.

## Verification and replay

[Plumb](constraints.plumb.in) checks both tracks against the period
columns, the field, assignments, gain range, selected IDs, endpoint
bounds and the intended refusal and conflict. [The distance checks](comparison.plumb.in)
use the original covariance for four direct and four profiled scores.
[The runner](../crossing_check.py) also solves the fits independently
using whitened QR and checks all 45 coefficients for each example.

The [signed-weight certificate](../crowding_dual.py) bounds the total
absolute weight error by $10^{-13}$. At most $10^{-10}$ coefficient
error per star, including clamping, gives less than $1.2\times10^{-10}$
on the normalization denominator. Propagating that interval through
the gain and allowing $5\times10^{-13}$ mag for the step gives less
than $10^{-11}$ mag on each reported difference. The first 2,150
equilibration scales have squared sum 32,594. The certified scaled
covariance floor $10^{-9}$ thus permits at most 0.000058 movement of
the whitened norm. The power ceilings round outward after this allowance.

Run from `research/stellar_population` with [the same pinned inputs](../panel/README.md#offline-replay),
Plumb `aaef3077`, its standard library and a new output directory.

```sh
python3 -B crossing_check.py "$R22_INPUTS" "$PP_INPUTS" "$out" --plumb "$PLUMB_BIN" --std "$std"
python3 -B crossing_check.py "$R22_INPUTS" "$PP_INPUTS" "$out" --plumb "$PLUMB_BIN" --std "$std" --replay
python3 -B -m unittest test_crossing
```

The output includes `summary.csv`, arithmetic and refitted host changes
in `hosts.csv`, the covariance and weights summary in `controls.csv`,
the generated workspace and three receipt directories.
The cases are design checks with a prescribed historical transfer.
No new outcome or study admission follows from them.
