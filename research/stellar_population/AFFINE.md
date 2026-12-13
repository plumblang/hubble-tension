# A sharp test with uncertain abundances

An abundance estimate can enter a stellar analysis in two distinct ways.
One can condition on its true value being identical in the two models.
Or the measurement can leave a range of possible true values, with
each explanation allowed its own fit in that range. A star has one
physical abundance. Separate nuisance fits reflect what is unknown
about it. The distinction changes whether the models can be told apart.

For the weaker [alternative reduction](../pantheon_screening/ATTACHMENT.md)
at an imposed old calibration shift of 0.0146 mag, suppose both fits
allow 0.003 mag of other bias in each host. With an illustrative
abundance slope limit of 0.2 mag/dex, a **host abundance uncertainty
of 0.00125 dex per fit** can then make every stellar mean identical.
This needs only an affine calibration. No observation here establishes
that these errors occur. The sensitivity asks how well metrology would
have to rule them out.

## Experiment

Use the [515-star design](BALANCE.md) in the original eleven galaxies.
Take a new independent geometric modulus minus the new intensity-mean
F160W magnitude of star $i$ in host $h$. Compare the two sets of
conditional mean vectors

$$
 \mu_i=a+b p_i+j k_i+\gamma(z_i+\delta_h)+e_h+\kappa_i g_h.
$$

Here $p_i$ is the stored log period relative to ten days, $k_i$ the
printed colour, and $z_i$ the assigned abundance. Hold selection,
periods and colours fixed. Keep the calibration of the old observations
fixed as well. The two fits can independently choose their intercept,
period and colour slopes, $|\gamma|\le\Gamma$, host abundance offsets
$|\delta_h|\le D$ and other host biases $|e_h|\le B$. Abundance errors
are outside $B$. For $D=0$ no bound on $\gamma$ is needed. The model
contains no additional nonlinear term. An independent likelihood for
the abundances would be a different experiment.

The calibration explanation has $g_h=0$. Under the force use the
[monotone stellar response](README.md#a-positive-prediction-through-the-signed-fit)
with independently variable old and fresh coefficients in $[4.11,5.17]$,
even for repeated stars. Requiring the coefficients of remeasured stars
to agree could narrow this class.
Allow any of the fifteen fields out to the half-width multiplier
$10673/10334$. Keep the Milky Way, LMC and NGC 4258 screened.
The forces in NGC 4424 and NGC 4639 must then also vanish. The geometry
must be unaffected. Impose a positive old calibration shift $C$ through
the same signed old fit. The results below are for that constraint.
They do not require a separate fit to each of the 77 supernova rows.

## A contrast using every star

Use the following percentages of the positive and negative sides of
one weighted mean difference. The numbers were chosen to cover all
field patterns and to allow exact matching on the assigned coordinates.
They change the earlier [host weights](../pantheon_screening/GEOMETRY.md).
The two contrasts have different purposes and different assumptions.

| Side | Host | Share | Stars |
|---|---|---:|---:|
| Target | NGC 691 | 3% | 28 |
| Target | NGC 1015 | 22% | 18 |
| Target | NGC 2608 | 3% | 22 |
| Target | NGC 3583 | 20% | 54 |
| Target | NGC 5643 | 7% | 251 |
| Target | NGC 7250 | 22% | 21 |
| Target | NGC 7541 | 9% | 33 |
| Target | NGC 7678 | 8% | 16 |
| Target | UGC 9391 | 6% | 33 |
| Control | NGC 4424 | 20% | 9 |
| Control | NGC 4639 | 80% | 30 |

[The weights](sharp_weights.csv) use zero-based R22 indices. Host
codes follow the order above. Multiply the numerator by the sign and
divide by the denominator to obtain $w_i$. Every star has positive
weight within its side, at least 5% of its equal share within its host
and at most $1/30$ of the whole side. In exact arithmetic,

$$
 \sum_i |w_i|=2,\qquad
 \sum_i w_i(1,p_i,k_i,z_i)=0.
$$

[The optimizer](sharp_weights.py) minimizes $\sum_i w_i^2$ for the
specified shares and weight limits. Write $v=|w|$ and $Lv=r$ for the
host and moment equations. A floating optimization proposes which
bounds are active. Solve the free equations over the rationals for
multipliers $\lambda$, then verify that clipping $L^T\lambda$ to
the permitted intervals gives $v$ and $Lv=r$. For any feasible $u$,
$(v-L^T\lambda)^T(u-v)\ge0$, proving optimality. Independent errors
of common standard deviation $\sigma$ give contrast deviation between
$0.22900276\sigma$ and $0.22900277\sigma$. This optimizes only the
within-host weights under these constraints. No stellar residual
enters the construction.

## Why this reaches the least favourable signal

Write $W$ for the largest old response to unit strength. The
[certified influence calculation](COINCIDENCE.md#certification) chooses
the larger stellar coefficient on positive entries of the old linear
functional and the smaller on negative entries. After summing within
each host the resulting coefficients are positive. Their total error
on any binary pattern is below $2\times10^{-12}$. For a fixed field
and set of active targets, hold the anchors and inactive targets at
their upper field endpoints. Put other hosts at their lower endpoints.
Every possible active member must be **strictly** below the least of
the held upper endpoints. If a required target fails, discard the
pattern for that field.

Take the largest old coefficient over each of the 352 nonempty feasible
target patterns. Repeat for the positional assignment and for the union
of the four alternative host-weight assignments. For every proper
subset with active target share $s$, the coefficient is less than
$(s-0.009)W$ in its family. With all targets active, the maximum occurs
at the 0.4 Mpc potential rule on 32 hosts. The intervals for $W$ are
$(4.74158880,4.74158881)$ in positional order and
$(4.61591115,4.61591116)$ in the alternative family, attained in q00.
That pattern is available even at the printed field widths.

At every positive threshold in $g$, the old contribution per unit
strength is therefore at most $Ws$. Integrate over thresholds. The
old correction obeys $C\le W\sum_h p_h^{\rm target}g_h$ using the
positive host shares above. Thus the fresh physical part of $w^T\mu$
is at least

$$
 A=4.11 C/W.
$$

The 32-host example attains equality. Set its strength to $C/W$ and
all fresh responding coefficients to 4.11. All nine targets then have
the same signal $A$. This strength corresponds to an enhancement below
0.15 at every tabulated $C$. The layer argument uses the order of the
field values and allows arbitrary changes of stellar coefficients
within their range. It assigns no joint probability to the field box.

## Exact boundary between the two mean sets

Fix $C$ for which the 32-host example at $g=C/W$ is admissible, as in
the four rows below. Both exact thresholds here refer to this experiment.
For other $C$, the inequality for the contrast still applies, but
attainment needs a feasible witness.

Set $T=B+\Gamma D$. Each side of the test can move the contrast by
at most $2T$. Any two corresponding mean vectors therefore differ in
their contrast by at least $G=A-4T$. Since the sum of absolute weights
is two, the smallest possible maximum coordinate difference satisfies

$$
 \inf_{\mu_F,\mu_R}\|\mu_F-\mu_R\|_\infty
 = \tfrac12\max(0,A-4T).
$$

For attainment use the 32-host example. Give the rival an intercept
$A/2$ and both models the same slope $\Gamma$. Let $s_h=1$ on targets
and $-1$ on controls. Under the force set $e_h=-s_h B$ and
$\delta_h=-s_h D$. Reverse both signs for the rival. The difference
at every star is $s_h(A/2-2T)$. When $T>A/4$ scale the two allowances
down proportionally to reach equality. Thus **one common abundance
shift per host in each fit** suffices. The construction also works if
independent star offsets within the same bound are allowed.

This result distinguishes the two treatments of the unknown
abundances. In the [common-coordinate calculation](COINCIDENCE.md#a-common-error-in-one-galaxy-is-different)
the models share the same true abundances. It permits nonlinear
curves but forbids the different host shifts used in the example here.
One cannot use its separation to claim two fits with unknown nuisance
values will disagree. A simultaneous measurement of abundance would
need its own response and uncertainty model.

## How much measurement precision is enough?

Take centered Gaussian errors with arbitrary joint covariance and each
row's marginal standard deviation at most $\sigma$. For a one-sided
size of 0.005 and at least 90% power against every alternative, the
exact requirement when $G>0$ is

$$
 \sigma\le \frac{G}{2(z_{0.995}+z_{0.9})}.
$$

For sufficiency, reject the rival if $w^T Y>2T+2\sigma z_{0.995}$.
The standard deviation of this contrast is at most $2\sigma$ by the
triangle inequality. For necessity use the attaining pair above and
the single random error $s_h\sigma Z$ shared across all stars, with
$Z$ standard normal. The mean vectors differ along exactly this same
direction. Even the best test for this simple pair then has power at
most $\Phi(G/(2\sigma)-z_{0.995})$. Singular covariance is allowed.
At $G\le0$ the two explanations can agree on the entire distribution.

Here are [outward brackets](affine.csv) at $B=0.003$ mag. The critical
$D$ for equality uses the illustrative $\Gamma=0.2$ mag/dex. The noise
limit in the last column uses $D=0$. These are separate calculations.
One millimagnitude (mmag) is 0.001 mag.

| Assignment and $C$ (mag) | $A$ (mmag) | Critical $D$ (dex) | $\sigma$ limit at fixed $C$ (mmag) |
|---|---:|---:|---:|
| Positional, 0.0427 | 37.01228 | 0.03126535 | 3.24213 |
| Alternative, 0.01424 | 12.67927 | 0.00084909 | 0.08805 |
| Positional, 0.048 | 41.60631 | 0.03700788 | 3.83762 |
| Alternative, 0.0146 | 12.99982 | 0.00124977 | 0.12960 |

The first two rows evaluate the design at strict necessary calibration
bounds. They give limiting sufficient precision targets. Equality there
does not pass the development checks, so these rows establish no exact
optimum over the campaign's accepted set.
The last two have [numerical examples](../pantheon_screening/ATTACHMENT.md).
The weakest alternative assignment is hypothetical and the automatic
baseline comparison at that point remains unresolved. Restricting the
family, changing the noise model or adding measurements can change
the optimum. In particular these thresholds do not estimate what the
instruments can achieve. At the [released covariance](FULL_INFORMATION.md)
the weak example is already difficult to detect before fitting
unmeasured host abundances.

## Reproduce

Use the [pinned R22 and Pantheon+ inputs](README.md#sources-and-replay).
Run in this directory.

~~~sh
python -B -m unittest -v test_affine
work=$(mktemp -d)
python -B affine.py "$R22_INPUTS" "$PP_INPUTS" "$work" --source "$PLUMB_SOURCE" --plumb "$PLUMB_BIN"
python -B affine.py "$R22_INPUTS" "$PP_INPUTS" "$work" --source "$PLUMB_SOURCE" --plumb "$PLUMB_BIN" --replay
~~~

[The native module](affine.plumb.in) checks the weights and moments,
noise norm, 704 layer bounds and the numerical threshold calculations.
[Python](affine.py) verifies the stellar coordinates, old fit,
enumeration, active sets and normal quantiles. The integration over
thresholds and the statistical proof above are external to Plumb.
[The tests](test_affine.py) also whiten the calibration problem using
QR and check layers independently by their largest active lower endpoint.
Every output is a design condition. No new stellar measurement is tested.
