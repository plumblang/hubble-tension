# Three comparisons can survive one unknown step

A single change in the luminosity law at an unknown metallicity can
[erase a weighted comparison](ANCHORS.md#what-the-gap-can-hide).
There is a way to protect the test. Make three comparisons with the
same target galaxies, controlling the cumulative metallicity weights
of each. **Use the median.** Any one step, of either sign and any height,
can change at most one of the three results.

Three is the minimum for the guarantee below among fixed linear
comparisons with the prescribed target shares. The result holds at the
released design coordinates, with independently chosen calibration
functions under the two hypotheses. It concerns a possible new
experiment. No unused stellar outcome enters this calculation.

## Experiment

Start from the [1,027-star design](ANCHORS.md) and the [proposed
measurement](BALANCE.md#what-to-measure) of geometric minus photometric
distance for each star. In magnitudes, model its conditional mean as

$$
m_i = \alpha + b p_i + R k_i + \gamma z_i + H\,1\{z_i\le t\}
      + e_{h(i)} + \kappa_i g_{h(i)} .
$$

Here $p_i,k_i,z_i$ are the fitted log-period, printed colour and fitted
metallicity. The intercept and three slopes are unrestricted. Each
explanation may have its own $H,t$ and other host errors $|e_h|\le B$.
A uniform calibration is included in the intercept. Under the uniform
rival $g_h=0$. Under the force hypothesis the four control hosts have
$g_h=0$, with nonnegative $g_h$ on the nine targets. The population
model permits $4.11\le\kappa_i\le5.17$. All these claims require fixed
membership, the specified transfer to the future measurement and a
[common monotone field response](README.md#a-positive-prediction-through-the-signed-fit).
Unrestricted environment-dependent calibration can still duplicate a force.

A comparison uses nonnegative target weights whose sums in the nine
hosts equal the geometric shares $p_h^*$, and subtracts a nonnegative
weighted control mean. Both totals are one. Denote the signed weights by
$w_{ji}$ for comparison $j$. For any such comparison, the force
contribution before calibration and errors is at least

$$
 G = 0.03677167\ {\rm mag}\quad\text{(published order)}
 \qquad\text{or}\qquad
 G = 0.01261472\ {\rm mag}\quad\text{(broad assignment family)} .
$$

The [earlier bound](README.md) applies because each host contributes a
positive average, with every stellar coefficient above the same floor.
The controls need only total one and have zero direct response. Each
comparison can move by up to $2B$ under either explanation.

## How to contain the step

Divide the metallicity axis into windows and assign successive windows
to comparisons 1, 2 and 3 in rotation. Enforce zero total signed weight
**inside each window** and match the three linear moments across each
comparison as a whole. Then each signed cumulative weight

$$
 F_j(t)=\sum_{z_i\le t} w_{ji}
$$

is zero outside its own windows. The step changes comparison $j$ by
$H F_j(t)$. At most one entry of $(F_1,F_2,F_3)$ can be nonzero at
any threshold. The [step table](median_steps.csv) shows all changes
at the fitted coordinates.

| Comparison | First window | Second | Third | Fourth |
|---|---|---|---|---|
| 1 | Below −0.311 plus LMC | [−0.214, −0.194) | [−0.161, −0.081) | [0.006, 0.072) |
| 2 | LMC plus [−0.2699, −0.267) | [−0.194, −0.190) | [−0.081, −0.035) | [0.072, 0.106) |
| 3 | [−0.267, −0.214) | [−0.190, −0.161) | [−0.035, 0.006) | [0.106, 1) |

The two first windows meet at the LMC value. At that value comparison
1 has just returned to zero. Comparison 2 has just acquired a negative
weight. The argument works if the LMC moves together as one atom anywhere
in [−0.31, −0.27] dex **for assigning the step only**. All three slopes
are still defined at the released coordinates. A shift in the LMC's
linear calibration needs a separate bound. Real star-to-star abundance
variation can invalidate this construction. The quoted uncertainty gives
no hard physical bound.

The windows were selected using only the design coordinates. For each
fixed window assignment, minimize $\sum_i w_{ji}^2$ subject to the above
constraints. Write $a$ for unsigned weights, $Ma=b$ for the equalities.
The [solver](median.py) proposes the positive entries numerically and
solves for multipliers exactly. It verifies $a=\max(0,M^T\lambda)$ and
$Ma=b$ with rational arithmetic. Convexity gives the minimum on these
windows. No global optimum over window choices is claimed.

| Comparison | Active stars | LMC share | Weight norm | SD from reused covariance (mag) |
|---|---:|---:|---:|---:|
| 1 | 150 | 0.21000 | 0.29084 | 0.10185 |
| 2 | 99 | 0.28884 | 0.29033 | 0.15788 |
| 3 | 97 | 0 | 0.29088 | 0.14415 |

The [three estimates](median.csv) use 324 distinct stars. Some LMC
stars enter twice. The construction needs no independence between
comparisons. The quoted standard deviations apply to the released
stellar covariance with geometry treated as exact. They are much larger
than the sufficient noise levels below.

## Why three suffice

In a noiseless uniform model at least two scores lie in $[-2B,2B]$.
For any force mean in the stated class at least two exceed $G-2B$.
Their medians separate if $G>4B$. In the broad case at $B=0.003$ mag
this leaves 0.00061472 mag, even for an arbitrarily high step.
Two steps **within one hypothesis** can invalidate the result. Add 0.062 mag
below the LMC value and subtract it at or below that value. Only the
LMC rows retain a negative shift. On a zero signal the three
comparisons give 0.01302009, 0.01790836 and 0 mag, so the median
exceeds 0.013 mag. This counterexample uses two steps in the same model. It implies no physical preference for this error law.

For fixed nuisance parameters and centred Gaussian errors, let $s$
bound the marginal standard deviation of each comparison. Reject the
uniform model when the median exceeds $2B+2.807034s$. Under the null
at least one of the two clean scores must then exceed this threshold,
so the false-alarm probability is below $2(0.0025)=0.005$. Under a
force at least one of the two clean scores must fall below or at the
threshold for a miss. The miss probability is at most 0.10 when

$$
 (2.807034+1.644854)s < G-4B .
$$

With independent stellar errors each of SD at most $\sigma$ one can
take $s=0.291\sigma$. With arbitrary joint Gaussian correlations, the
absolute sum of the weights gives $s=2\sigma$. The following
**per-star** SD limits in mag suffice at $B=0.003$ mag. Count shared
geometric errors as shared errors or bounded offsets exactly once.

| Input family | Independent | Arbitrary correlations |
|---|---:|---:|
| Published order | 0.01912 | 0.002782 |
| Broad assignment family | 0.00047450 | 0.00006904 |

The bounds allow a different clean pair under each explanation. They
do not allow the nuisance parameters to be chosen after observing
random errors.

## Why two can fail

Consider any two fixed comparisons with these host shares, followed by
any decision rule. Write $F(t)=(F_1(t),F_2(t))$. Use the nominal LMC
coordinate. The 21 NGC 7250 stars share no exact metallicity coordinate
with any other host. Among 948 distinct metallicities $z_1<\cdots<z_{948}$,
the indicator $r_k$ of NGC 7250 changes 13 times. Moving the common
LMC value can create a tie with NGC 7250. The nominal value suffices
to exhibit two indistinguishable hypotheses. The prescribed NGC 7250 mass
in each comparison is $c=189317843895/901507155160$. Summing by parts,

$$
 c(1,1)=\sum_{k=1}^{947} (r_k-r_{k+1})F(z_k).
$$

Choose the pair of the 13 vectors with largest absolute determinant.
Cramer's rule expresses every one of the 13 in this basis with both
coefficients of magnitude at most one. If all are collinear use a
longest vector. Thus two step vectors can produce $c(1,1)$ with each
coefficient bounded by 13.

Take the [hypothetical constant response](README.md#which-biases-make-an-independent-test-impossible)
$A<0.0146(4.11)/4.61591115$ mag on all nine targets. After opposite
host biases of $B=0.003$ mag the remaining shift is $(A-4B)(1,1)$.
A step in one explanation and a different step in the other can cancel
it. Each needs height at most $13(A-4B)/c<0.062$ mag. Both summaries can
therefore be identical even without noise. With the same additive
noise law their joint distributions agree.

This minimum of three pertains to fixed contrasts with these target
shares and step allowances of at least 0.062 mag per explanation.
The smaller allowance of 0.00715 mag from the [single-comparison
argument](ANCHORS.md#what-the-gap-can-hide) only rules out one.
Neither necessity argument applies to arbitrary encodings of the
full stellar vector. Even that vector has [limited statistical power](ANCHORS.md#how-much-information-is-in-all-1027-stars)
with the old covariance.

## Reproduce

Use the [pinned files and compiler](README.md#sources-and-replay).
From this directory run

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
work=$(mktemp -d)
python -B -m unittest -v test_median
python -B median.py "$R22_INPUTS" "$work/study" --source "$PLUMB_SOURCE"
python -B median.py "$R22_INPUTS" "$work/study" --source "$PLUMB_SOURCE" --replay
~~~

The [Plumb module](median.plumb.in) checks window membership and local
balance, target masses, three matched moments, squared norms, threshold
arithmetic, the one-step example, two-step conflict and a missing-score
refusal. It uses 346 positive entries with exact integer numerators
from the staged CSV. Python checks source identity, optimality on the
chosen windows, all cumulative vectors, the 13 boundaries and the
Gaussian quantiles. The proofs above supply the universal statements.
The [tests](test_median.py) independently verify least-squares solutions,
all LMC orderings, heterogeneous slopes, degenerate pairs, overlap
failures, a changed row and the error bounds. Both pinned compilers
reproduced the same receipt and all 13 expectations.
