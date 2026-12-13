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
threshold of six. At one repetition the upper limit is 18.20%.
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

## Verification

Run the following with the [same inputs and binaries](README.md#reproduction).
The workspace must start empty. The scripts use no prospective outcomes.

~~~sh
python -B repeats.py --design-only
export PP_INPUTS PLUMB_SOURCE
python -B -m unittest -v test_repeats test_colour
python -B repeats.py "$PP_INPUTS" "$WORK" --plumb "$PLUMB" --source "$PLUMB_SOURCE"
python -B repeats.py "$PP_INPUTS" "$WORK" --plumb "$PLUMB" --source "$PLUMB_SOURCE" --replay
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
