# Can screened anchors close the metallicity gap?

Adding the Large Magellanic Cloud (LMC) and NGC 4258 helps match the two
stellar populations on the assigned metallicity scale. It leaves a sharp
limitation. **Every allowed set of weights differs by at least 7 percentage
points across some metallicity threshold.** A verified 25-star comparison
attains that minimum. This is a property of the released design. We used
no measured F160W magnitudes or residuals as outcomes.

## Sample and assumptions

Start with the [nine targets](../pantheon_screening/GEOMETRY.md) and
the two original controls, NGC 4424 and NGC 4639. Preserve every target
host's geometric share. Let any combination of the two original controls,
NGC 4258 and HST LMC provide the negative side of the contrast. All four
are screened under the stated field assumptions. Use nonnegative weights
on each side and normalize each side to one.

The [released R22 equations](README.md#sources-and-replay) include 2,150
supernova-host Cepheids, 443 in NGC 4258, 55 in M31, 270 ground-based
LMC, 143 ground-based SMC and 69 HST LMC observations. The Milky Way
contributes external constraints. It has no star-level rows in Table 2.
M31 and the SMC have no screening guarantee in this exercise.

Our main calculation uses 476 target and 39 original control stars, plus
443 NGC 4258 and 69 HST LMC stars. These 1,027 rows have zero loading on
the ground-to-HST zero point in FITS column 45 (zero-based). The LMC
points all receive a **single assigned [O/H] value**. [Riess et al.,
p. 24](https://arxiv.org/pdf/2112.04510v3#page=24) adopt −0.29 ± 0.02 dex
for that sample. The calculation conditions on the fitted value. It
does not measure the individual LMC abundances. Only 17 of 69 HST LMC
and 85 of 443 NGC 4258 stars have periods above 20 days, versus 408 of
476 target stars.

Balance the weighted means of FITS log-period relative to ten days,
printed F555W−F814W and FITS [O/H] across the two sides. This eliminates
a common intercept and three common linear slopes on those coordinates.
Printing colours to 0.01 mag still permits a true weighted colour
difference up to 0.01 mag from rounding alone. [The signed influence
calculation](README.md) addresses a different estimator.

## Two different ways to match populations

Write $F(t)$ for the target weight at or below metallicity $t$ minus
the corresponding control weight. The area $W_1=\int |F(t)|\,dt$
controls the effect of smooth calibration errors. For a common function
with Lipschitz constant $K$, the error magnitude is at most $K W_1$.
A single unknown step of height $H$ can instead contribute as much as
$H D$ with $D=\max_t |F(t)|$.

The table reports numerical linear-programming results using the
released coordinates. The first row also has an [exact lower bound and
a minimum-variance witness](BALANCE.md). The number of active stars
can differ across optimal solutions.

| Controls | Minimum $W_1$ (dex) | One numerical solution |
|---|---:|---|
| Original two, each share 1/2 | 0.015082304941 | 19 active stars |
| Add NGC 4258, free control shares | 0.015082304941 | Unchanged minimum |
| Add HST LMC alone | 0.000637925693 | LMC share 0.210001488, 20 active |
| Add NGC 4258 and HST LMC | 0.000330729949 | LMC share 0.210001488, 22 active |
| Same, original two shares equal | 0.000335063819 | 24 active |
| Both anchors, ground LMC allowed | 0.000329198647 | Ground zero point reappears |

NGC 4258 reaches −0.22582 dex, above the old minimum of −0.22785.
All 21 NGC 7250 stars lie below −0.25. Only LMC controls can reach
that tail. Two NGC 7250 stars and one UGC 9391 star even fall below
the LMC value. Retaining at least $\eta$ times each target's uniform
within-host weight implies $W_1\ge 0.00055136\,\eta$ dex from those
three alone.

The minimum-area solution using four controls has $D=0.180662$. Its
control shares in the order NGC 4424, NGC 4639, NGC 4258, HST LMC
are 0.0416527, 0.2898684, 0.4584774 and 0.2100015. With these shares
fixed and $W_1\le0.005$ dex, minimizing the largest weight relative to
the star's within-host uniform share gives a factor of 2.93124. This
uses 365 stars and has effective sample sizes 65.7 and 91.0 on the two
sides. The corresponding distances in log-period and printed colour
are 0.07970 and 0.07841 mag respectively.

## A sharp bound for one unknown step

Write $c=189317843895/901507155160$ for the NGC 7250 target share
and $q$ for the HST LMC control share. No target star has the exact
assigned LMC value. Therefore $F$ jumps by $-q$ at that value, which
requires $q\le 2D$. At −0.25 dex the target mass is at least $c$ and
the control mass is exactly $q$. Thus $D\ge c-q$ and

$$
D\ge c/3=12621189593/180301431032=0.07000049595147\ldots
$$

This argument applies even before balancing the three slopes.
[An exact solution](threshold.py) on 25 released rows satisfies all
three equations and every host constraint. Its cumulative gaps just
before the LMC value, at that value and at −0.25 dex are respectively
$+c/3,-c/3,+c/3$. All other gaps are bounded by $c/3$. The
[Plumb module](threshold.plumb.in) checks catalogue support, positivity,
normalization, moments and every change in that witness's cumulative
mass. The universal inequality above follows from the two support facts.
The witness has $W_1=0.02677306408$ dex. Imposing $W_1\le0.005$ dex
while minimizing $D$ gives a numerical optimum of 0.07384095242.

### What the gap can hide

Take the [explicit all-target example](README.md#which-biases-make-an-independent-test-impossible)
at a 0.0146 mag correction under the broad covariance assignment.
The fresh contrast has mean $A\le0.0146(4.11)/4.61591115<0.01299982$
mag. Suppose each explanation permits a bias of $B=0.003$ mag per
host **plus** a shared metallicity step of either sign and unknown
threshold, with height at most $H=0.00715$ mag. Count distinct errors
only. The step cannot also be part of the $B$ allowance.

For any fixed weighting, choose a threshold where $|F|=D$. Move the
two explanations toward each other using opposite target and control
biases, then opposite steps of height $(A-4B)/(2D)$. The required
step is at most 0.00714150 mag. In fact

$$
4B+2H(c/3)=0.01300100709\ldots>A.
$$

This aligns **one scalar** even before noise. The margin is just
0.00000119 mag at the stated upper endpoint. The threshold may depend
on the chosen weights. There is no claim of matching all stellar
magnitudes at once. If an external calibration fixes the same step
for both explanations, its contribution cancels from their difference.
Neither the size nor existence of such a step has been established.

## Calibration cost and independence

The two geometric priors in rows 3213 and 3214 have standard deviations
0.032391 and 0.026300 mag. At the minimum-area shares their combined
standard deviation is 0.015844 mag under the released covariance.
Allowing ground LMC adds a loading near 0.21 on a 0.10 mag zero-point
prior. The 365-star solution applied to the released stellar covariance
has standard deviation 0.095435 mag. These describe the old measurements.
A new experiment needs its own error model.

The anchor observations informed the distance ladder. They cannot
supply an independent outcome. A prospective test needs a fresh or
genuinely held-out selection, geometric measurements, verified screening,
and a model for how calibration and selection change the fitted response.

[Three comparisons of the same stars](MEDIAN.md) can protect against
one step of unknown height and location. The resulting median requires
a much smaller uncertainty than the released data provide.

## How much information is in all 1,027 stars?

A lost signal in a weighted average might still be visible in the
individual measurements. Give the observer the full vector, exact
geometric distances and the direction of the effect in advance.
Condition on a repeat with the released principal covariance $V$ and
centred Gaussian errors. Let $u$ equal one on every target row and
zero on the controls. Put an intercept and the three linear coordinates
in $X$. All four coefficients can differ between the hypotheses.

The [native fits](information.plumb.in) use synthetic responses. For
a unit shift in magnitudes, the projected information in inverse
square magnitudes is

$$
 693.71057 < I=\min_b (u-Xb)^T V^{-1}(u-Xb) < 693.71058 .
$$

This corresponds to an effective uncertainty of 0.03797 mag. For the
specified target shift $A$, choose bias signs under each hypothesis
that close the gap by $4B$. The closest two Gaussian means are then at
distance $(A-4B)\sqrt I$ when $A>4B$. The most powerful test of that
pair bounds every test required to work uniformly over the nuisance
parameters. Here are outward ceilings at a false-alarm probability of
0.005, recomputed for the [same six examples](BALANCE.md).

| Calibration $C$ in mag | Old and fresh slopes | Assignment | $B$ in mag | Power ceiling |
|---|---|---|---:|---:|
| 0.048 | Same constant | Published | 0 | 12.0306% |
| 0.1538965945 | Same constant | Published | 0 | 97.2598% |
| 0.048 | Separate | Published | 0 | 6.9440% |
| 0.1538965945 | Separate | Published | 0 | 82.5787% |
| 0.0146 | Separate | Continuous family minimum, q00 weights | 0 | 1.2761% |
| 0.0146 | Separate | Continuous family minimum, q00 weights | 0.003 | 0.5395% |

The [continuous-family example](../pantheon_screening/ATTACHMENT.md)
clears all eight numerical limits under a hypothetical assignment.
Its automatic baseline verdict remains unresolved. It has
$A=0.0146(4.11)/(C/g)\approx 0.01299982$ mag, with old effective
coefficient $4.61591115<C/g<4.61591116$. The weakest cases therefore
remain difficult even with every stellar measurement. The much higher
second ceiling concerns a large, known, uniform direction. It gives
no comparable guarantee across the entire family.

One extra nuisance in the last row illustrates the scale of the problem.
At $z\le-0.17$ dex allow a common step of $171799/2^{30}$ mag with
opposite signs under the two hypotheses. It touches 72 targets and
140 controls. The staged difference is
$(1073546/2^{30})u-2(171799/2^{30})1\{z\le-0.17\}$. The first
coefficient differs from $A-4B$ by less than $7.05\,10^{-10}$ mag.
After projection that rounding changes the distance by less than
$27(7.05\,10^{-10})$ since $\sqrt I<27$. The certified squared
distance is in $(0.00063390,0.00063392)$ for the staged pair. After
allowing for rounding the power ceiling is **0.5377%**. This one
choice suffices for an upper bound. Other steps might reduce it further.
A new measurement design would require a new covariance calculation.

## Reproduce

Follow the [input and compiler instructions](README.md#sources-and-replay).
From this directory run

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
work=$(mktemp -d)
python -B anchors.py "$R22_INPUTS"
python -B -m unittest -v test_anchors test_information
python -B threshold.py "$R22_INPUTS" "$work/study" --source "$PLUMB_SOURCE"
python -B threshold.py "$R22_INPUTS" "$work/study" --source "$PLUMB_SOURCE" --replay
python -B information.py "$R22_INPUTS" "$work/full" --source "$PLUMB_SOURCE"
python -B information.py "$R22_INPUTS" "$work/full" --source "$PLUMB_SOURCE" --replay
~~~

[The numerical calculation](anchors.py) checks source hashes, host
indicators, the transport integral against SciPy's independent routine
and linear-programming objectives. Four printed anchor periods lie near
rounding ties. We use FITS period coordinates throughout. [Tests](test_anchors.py)
check the witness at every catalogue boundary using rational arithmetic
and reject a changed staged row or assigned LMC abundance. Both the
study compiler and Plumb 0.4.0 reproduced the same receipt and all eight
expectations on two numerical stacks. For the full vector the same
builds also agreed on all seven expectations and the receipt body.
[Python](information.py) bounds Gaussian probabilities using rational
arithmetic. The [independent tests](test_information.py) reconstruct the
projection by whitening and QR and reject changed staged inputs.
