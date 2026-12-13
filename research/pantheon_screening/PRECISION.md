# How precise would the paired measurements have to be?

**Six independent repetitions are necessary and sufficient** for 90%
worst-case power at size 0.005 in the fixed Gaussian experiment below.
A test of one signed linear combination needs ten. Testing the 45
directions separately, with an explicit bound on the overall false-alarm
probability, uses the information more efficiently.

One repetition is the **whole ten-galaxy vector**. Equivalently, six
repetitions have the precision of one vector with all host standard
errors divided by $\sqrt{6}$. The galaxies have already been studied.
This calculation neither proposes reusing them as a blind sample nor
establishes that additional exposures would give independent errors.

## What is fixed

Use the [45 possible binary patterns](colour_patterns.csv) and
[common colour-slope model](COLOUR.md) at the exact benchmark
$11.25\log_{10}(1.032)$ mag. Keep hypotheses, membership, physical assignment, colours,
filter identities, selection and the measurement process fixed. The
calibration and uniform-bias coefficients can vary freely. No paired
outcome or fit to individual light curves restricts the 45 patterns.
This is the experiment before looking at those outcomes.

Measure only $z_i=\mu_{{\rm Cepheid},i}-m_{115,i}$. With the notation
of the colour comparison the null mean is $Xb$ and the alternative
is $Xb-su$, where $X$ contains an intercept, colour and filter flag.
The vector $u$ records which of the ten hosts respond. The actual
amplitude $s=A-T$ is at least $s_u>0$, the smallest achievable for
that pattern. The bound is attained by placing the largest possible
weight below threshold. The two sides can use different $b$.

The [host errors](../stellar_reductions/pairs.csv) $a_i,b_i$ are
used here as design scales. The tip errors refer to reduced distances.
Applying them to the apparent tip at fixed colour is an extra assumption.
Apart from common terms in the span
of $X$, assume independent Gaussian host errors with variance
$a_i^2+b_i^2$. This assumption is unverified for the original
measurements. The colour reduction, host covariance, environmental
biases and selection could all change the result.

## A test attaining the target

For each pattern fit a unit step to the three nuisance columns
under the working variance $V$. Put

$$
 r_u=u-X(X^TV^{-1}X)^{-1}X^TV^{-1}u,\qquad
 h_u=V^{-1}r_u,\qquad I_u=u^Th_u,\quad D_u=s_u\sqrt{I_u}.
$$

Then $X^Th_u=0$ and $h_u^TVh_u=I_u>0$. For $n$ repetitions, let
$\bar z$ be their average. The statistic
$Z_u=-\sqrt{n}\,h_u^T\bar z/\sqrt{I_u}$ has unit variance and
mean zero under the null. If $u$ is the true pattern its mean is at
least $\sqrt{n}D_u$.

Fix a common margin $g$. Reject the uniform null if **any**
$Z_u>\sqrt{n}D_u-g$. The implementation rounds each cutoff down
using a lower bound for $D_u$. Let $c_u$ be the resulting cutoff.
Under the null the probability of at least one rejection is at most
$\sum_u\Phi(-c_u)$. Under an alternative at least the true pattern
fires with probability $\ge\Phi(g)$. All 45 statistics use the same
ten measurements. The union bound needs no independence between
them. The test addresses a composite alternative. A rejection would
not tell us which pattern generated the data.

For six independent vectors, $g=1.4477$ gives size below 0.00499928
and worst-case power above 92.6149%. For one vector under the
specified covariance, $g=-1.1221$ gives size below 0.004999 and power
above 13.090%. This exceeds the [single linear optimum](COLOUR.md)
of 9.66% without giving the model any additional observations.

## A limit on every test

Choose one feasible alternative at its smallest amplitude and the
closest allowed null, shifting $b$ to remove the fitted component.
For the $n$ independent vectors the two Gaussian means are separated
by $\sqrt{n}D_u$ in standard-error units. The likelihood ratio is
monotone in their standardized projected difference. At size 0.005
the most powerful test of this **one** pair of means has power
$\Phi(\sqrt{n}D_u-\Phi^{-1}(0.995))$. A test with uniform guarantees
must work for that pair.

The smallest $D_u$ is 1.667955 to rounding, for the pattern with only
NGC 7250 responding among the ten. At five repetitions even that
optimal test has power below 87.572%. This proves the exact integer
threshold of six. At one repetition this gives a ceiling of 18.20%.
Using [four alternatives](NONLINEAR.md) gives a sharper ceiling of
15.4829% and a different test guarantees at least 15.2467%.
For any one fixed signed linear contrast the best worst-case separation
is between 1.2744059 and 1.2744061 per vector. Nine repetitions fall
short and ten suffice. Allowing different linear weights by repetition
cannot help. The mean is common apart from nuisance columns and equal
weights minimize variance for any given sum of coefficients.

## What if errors are shared?

Suppose only the two scales in each host are known, with arbitrary
correlation between its two distance indicators. Retain Gaussian
differences and independent complete vectors. Use
$V_{ii}=(a_i+b_i)^2$, the greatest possible variance of a difference.
Keep hosts independent after projecting out the same common terms.
The true variance of every standardized statistic is now at most one.
The cutoffs and $g$ in this test are positive, so smaller variance can
only reduce the null tail and increase the true-pattern power. Perfect
anticorrelation attains the upper noise model. This gives another exact
integer threshold, **ten**. It does not cover arbitrary cross-host errors.
The variance bound alone would not justify using normal tails.

| Variance retained per host | Smallest $D_u$ | Minimum complete vectors | $g$ | Power lower bound | Ceiling one vector earlier |
|---|---:|---:|---:|---:|---:|
| $a_i^2+b_i^2$ | 1.667955 | 6 | 1.4477 | 92.61% | 87.58% |
| Unknown within-host dependence | 1.263508 | 10 | 1.3075 | 90.44% | 88.78% |
| Cepheid error only, perfect tips | 1.880739 | 5 | 1.6294 | 94.83% | 88.22% |
| Tip error only, perfect Cepheids | 3.121304 | 2 | 1.8110 | 96.49% | 70.73% |

The bottleneck in the last row is the 0.4 Mpc potential mask,
with six responding paired hosts. Even with perfect measurements of
one indicator, keeping the present errors on the other prevents 90%
power from one vector. The two idealized rows hold the same nuisance
columns free. Independent constraints on a colour slope are a separate
experiment.

**Correlation between repetitions** has a different effect.
For known covariance $V$ within every repetition and $\rho V$ between
any distinct pair, the information multiplier is
$n_{\rm eff}=n/[1+(n-1)\rho]$. Use this value in place of $n$ in
**both the statistic and its cutoff**. The mean carries all information about
a repeated common signal. The other directions in repetition space have
zero signal. With $\rho=0.016$, six vectors still suffice at $g=1.282$.
At $\rho=0.025$ every test of six vectors falls short. For $\rho\ge0.187$
even unbounded repetition cannot reach 90%. These are hypothetical
correlation structures. There is no estimate of the actual repeatability
of the ten measurements.

## How much does missing covariance cost?

[These nine designs](robust.csv) cross three colour calibrations with
three error models. Each entry is an **exact minimum number of independent
ten-host vectors** for 90% guaranteed power at size 0.005. Keep the same
45 alternative patterns and minimum amplitudes throughout. Each row
fits separate offsets for the two filters. For the first row use
$z^\star=z+\beta k$ in place of $z$ in every score, with $\beta$
known externally. The [calibration convention](COLOUR.md#measurement-model)
is $d=z+\alpha+\beta k+\gamma q$, so the coefficient of colour
in the null mean of $z$ is **minus** $\beta$. For example, at
$\beta=-0.863$ the input to the scores is $z-0.863k$. Reversing the
sign gives a null rejection probability of 63.37% for the NGC 7250
singleton score alone in the five-vector diagonal design. The
certificates use centred means throughout. With unknown slopes use
$z$ directly and cancel the colour columns in each score.

| Colour slope | Independent indicators and hosts | Unknown dependence within hosts | Arbitrary dependence within a vector |
|---|---:|---:|---:|
| Known exactly | 5 | 8 | 28 |
| One common free slope | 6 | 10 | 41 |
| Separate free slopes | 50 | 97 | 254 |

In the last column the 20 indicator errors may have **any joint Gaussian
covariance** with the specified marginal standard deviations. We observe
only their ten differences. Each complete vector is independent of every
other one. No scatter from the existing contrasts was used to choose
these directions. Unknown bias or changes in membership are outside
this experiment. With separate slopes no one signed linear test works
uniformly, but a collection of tests still can.

### A test that achieves each count

Let $U$ be the matrix of nuisance columns required by the row.
For each mask $u$ choose integer coefficients $h$ with $U^Th=0$ and
$h^Tu>0$. Use the following upper bounds $S_h$ on the standard
deviation of $h^Tz$, from left to right in the table,

$$
 \sqrt{\sum_i h_i^2(a_i^2+b_i^2)},\qquad
 \sqrt{\sum_i h_i^2(a_i+b_i)^2},\qquad
 \sum_i |h_i|(a_i+b_i).
$$

The last follows from the triangle inequality for standard deviations.
For the first two columns use the residual directions above with the
appropriate nuisance space. For the third, form the signed minors of
each selection of one more row than the number of columns in $U$.
Discard zero vectors and include both signs. Among this finite set,
maximize $h^Tu/S_h$ for each mask. Only feasibility of the chosen scores
is needed.

Reject if any $-\sqrt n\,h^T\bar z/S_h$ exceeds its cutoff.
Use the lower step bracket in $D=s_u h^Tu/S_h$, round $\sqrt n D$ down
to seven decimal places and subtract 1.282. For duplicate directions
keep the smallest cutoff. All cutoffs are positive. Each true direction
therefore gives power of at least $\Phi(1.282)>0.900078$ even if its
variance is smaller than the bound. The sum of the upper normal tails
is below 0.005 for eight of the designs.

For the remaining design, 41 vectors with a common slope and unrestricted
correlations, the 16 upper tails sum to about 0.005089. This overcounts
two incompatible noise alignments. Put $\sigma_i=a_i+b_i$ and let $r$
be the covariance between the two errors $\sqrt n\,\bar\epsilon_i/\sigma_i$
for NGC 1365 and 3972. Both variances are at most one. For normalized
coefficients $p=h_{1365}\sigma_{1365}/S_h$ and
$q=h_{3972}\sigma_{3972}/S_h$, a tighter upper bound on the standard
deviation of the score is

$$
 1-|p|-|q|+\sqrt{p^2+q^2+2pqr}.
$$

If $r\ge-0.9$, apply this bound to the score with lowest cutoff,
which has $pq<0$. Otherwise use it for the second score with $pq>0$.
In both cases the worst value occurs at the dividing point or its limit.
Replacing just that one tail in each branch gives size below **0.004984**.
The statistic stays the same in both cases. There is no need to estimate $r$.

### Why fewer cannot work

Choose one permitted pattern and shift the nuisance coefficients to
leave the residual $s_u w$, where $w=u-Ub$. The [locked
calculation](robust.plumb.in) checks one such $b$ per cell. The
first two columns use the Gaussian pair argument above. Independent
within-host errors realize the first column. Perfect anticorrelation
within each host realizes the second.

For the arbitrary covariance column put $t=\max_i|w_i|/\sigma_i$,
$v=w/t$. For independent standard normals $G,G_i$, construct

$$
 \epsilon_i=v_iG+\sqrt{\sigma_i^2-v_i^2}\,G_i .
$$

Set the two indicator errors to $a_i\epsilon_i/\sigma_i$ and
$-b_i\epsilon_i/\sigma_i$. They have the required marginal scales,
and their difference is $\epsilon_i$. A mean shift $-s_u t$ on the
single latent $G$ produces exactly the allowed change in the differences.
Even observing $G$ directly in each repetition is insufficient one
vector earlier. For example, with separate slopes the pattern with
only NGC 7250 responding can be hidden with $s_ut<0.242149$.

To check the conclusion away from singular covariances in the last
two columns, multiply each indicator error by $\sqrt{0.999}$ and add
independent Gaussian noise with 0.001 of its marginal variance. This
preserves the marginal scales and gives positive definite covariance.
Increase the latent mean shift by $1/\sqrt{0.999}$ to preserve the
signal. In all nine designs the resulting one-fewer power ceiling
is strictly below 90%. The [summary](robust.csv) gives outward bounds
on size and the ceiling. For the 253-vector example the ceiling is
below 89.933%.

These calculations evaluate a design with fixed errors and fixed
response. They supply no evidence that the actual errors have those
scales, that more observations could reach them, or that a tested
source responds as assumed.

## Verification

Run the following with the [same inputs and binaries](README.md#reproduction).
The workspace must start empty. The scripts use no prospective outcomes.

~~~sh
python -B repeats.py --design-only
export PP_INPUTS PLUMB_SOURCE
python -B -m unittest -v test_repeats test_colour
python -B repeats.py "$PP_INPUTS" "$WORK" --plumb "$PLUMB" --source "$PLUMB_SOURCE"
python -B repeats.py "$PP_INPUTS" "$WORK" --plumb "$PLUMB" --source "$PLUMB_SOURCE" --replay
python -B -m unittest -v test_robust
python -B robust.py "$WORK/nine" --plumb "$PLUMB" --source "$PLUMB_SOURCE"
python -B robust.py "$WORK/nine" --plumb "$PLUMB" --source "$PLUMB_SOURCE" --replay
~~~

The first command reads only the pinned [design columns](design_inputs.csv)
and [pattern table](colour_patterns.csv) for the calculation. Neither
contains any observed distance or difference. The full [runner](repeats.py)
also verifies the extraction, [historical contrasts](colour.py) and
amplitude brackets before constructing the directions by rational
projection. Use `tests(tag, effective, g)` to obtain the exact directions,
information and cutoffs under one noise model. The same tag now selects
the variance and distance brackets, and the constructor checks the
false-alarm budget. Pairing the within-host brackets with the diagonal
metric would give a single null rejection probability above 4.975%
in the six-vector test. The locked calculations always used matching
models. The [locked module](repeats.plumb.in) checks
all 180 distance brackets from integer sufficient statistics, including
the unit conversion for inverse squared millimagnitudes. Within each
filter first subtract the weighted means of the step and colour. Then
subtract the squared residual cross-product divided by the residual
colour sum of squares. A unit step has $u_i^2=u_i$. The [lock](repeats.lock)
binds the generated tables and the exact six obligations, including
an intended conflict and a refusal.

[Gaussian tails](../stellar_environment/power_bounds.py) use rational
bounds and monotonicity beyond six standard deviations. The repeated
experiment, the union bound, the two-mean likelihood argument and
physical assumptions remain external to Plumb. [Independent tests](test_repeats.py)
use floating-point least squares, distribution functions and 200,000
synthetic null draws across the two noise models. The proofs use no
Monte Carlo estimates.

The [nine-design runner](robust.py) uses the verified inputs from
the preceding calculations. The [separate lock](robust.lock) binds
405 direction and mask pairs, nine explicit nuisance shifts and the
design matrix. Plumb verifies cancellation, directional margins,
the one-fewer distance bounds, a wrong-slope conflict and an unknown
noise-model refusal. Python checks the inputs and overall false-alarm
bounds. [Independent tests](test_robust.py) use direct linear programming,
least squares and explicit 20-dimensional indicator covariance matrices.
