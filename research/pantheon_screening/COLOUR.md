# Can we cancel the fitted colour calibration?

**Yes, under a common colour slope.** A difference of four measured
galaxy quantities cancels the fitted zero point, slope and filter offset
even if all three are re-estimated on the same stars. At the specified
benchmark a binary force still predicts a signed effect. A uniform
Cepheid calibration error predicts zero. Giving each filter its own
free slope destroys this guarantee for any single signed linear contrast.

The most sensitive such contrast using all ten hosts has **9.66% worst-case
power** at size 0.005 in a specified Gaussian experiment. For an
[unrestricted test](NONLINEAR.md) the best worst-case power lies
between 15.2467% and 15.4829%. These are limits on a hypothetical repetition
of a fixed design. The existing galaxies were used for development.

## Measurement model

Use the [R24 Cepheid moduli](../stellar_reductions/pairs.csv) $C_i$,
[Hoyt Table 2](https://arxiv.org/pdf/2503.11769v1#page=14)
extinction-corrected apparent F115W tip magnitudes $m_i$ and colours
$k_i$ in [this extraction](../stellar_reductions/tip_fields.csv). Let
$q_i$ be 1 for the archival F444W filter and 0 for F356W. Then

$$
 z_i=C_i-m_i,\qquad
 d_i=z_i+\alpha+\beta k_i+\gamma q_i .
$$

Here $\alpha$ includes every common reference term, $\beta$ is the
colour slope and $\gamma=\beta\delta$ with colour offset $\delta$.
This follows directly from the
[anchor subtraction](../stellar_reductions/README.md#calibration-and-a-check-independent-of-the-chosen-colour-slope).
Allow all three coefficients to vary freely. For $X=[1,k,q]$ and
$c^TX=0$ we have $c^Td=c^Tz$ identically. The calibration coefficients
can be nonlinear functions of the observations. It suffices that the
calibration is **applied** with this design. In particular, changing
which filter groups enter the training fit is different from changing
the filters in $X$.

For the physical prediction hold the measured colours, membership, host
assignment and reduction fixed. Transfer the change in Cepheid modulus
to the paired R24 sample, and give the tip the same magnitude change
in F115W and the long-wavelength band so its colour stays fixed. Under
the [binary response and field assumptions](TARGETS.md), let $u_i$ mark
a responding host. There is one common positive response $A$ for the
Cepheids in such hosts, with tip correction $T\le0$ in true minus
inferred modulus. Write $s=A-T>0$. The sign alone suffices for the
direction of the change. Every numerical lower bound on $s$ below uses
the [normalized tip law](colour.plumb.in) at the same enhancement $x$,

$$
 A=11.25\log_{10}(1+x),\qquad
 T=2.5\log_{10}\!\left(\frac{1-0.04663(1+x)^{8.389}}{1-0.04663}\right).
$$

If the unperturbed mean belongs to the span of $X$, a uniform bias or
unchanged gravity gives mean zero. The force predicts $-s\,c^Tu$.
Environment-dependent errors, varying tip populations and colour-dependent
selection can imitate or erase this mean.

## Four galaxies suffice

The [field intervals](https://github.com/marcushogas/Distance-Ladder-Fifth-Force/blob/1028917584506d4c66692ef31cc0e664841c39b3/data/Table_I.txt)
give an extra implication. NGC 4536 can respond only for potential at
0.4 Mpc. In that case its lower field exceeds the upper fields of NGC
2442, 4038 and 5643 by 0.43000, 0.10362 and 0.60966 dex, respectively.
If NGC 4536 responds, all three must respond. Choose any of the three
as $j$ and either NGC 4424 or 4639 as $\ell$. The latter are always
screened. Form

$$
 L=z_{7250}-z_{4536}+\lambda(z_j-z_\ell),\qquad
 \lambda=\frac{k_{4536}-k_{7250}}{k_j-k_\ell}.
$$

Each difference stays in one filter. Both denominators and numerators
are positive and $\lambda>1$ in all six choices, even allowing half a
printed digit on each colour and recomputing the ratio. The contrast
cancels the common slope. At the benchmark NGC 7250 responds, so
$1-u_{4536}+\lambda u_j\ge1$. The normalized tip law then gives
$E[L]<-0.188949$ mag. Checking the product of this factor and the
minimum step **within each pattern** tightens the result. Across the
six choices and 45 patterns, $E[L]<-0.202132$ mag at printed colours.
Allowing half a last digit per colour and recomputing the coefficients
still gives $E[L]<-0.199123$ mag. The least separation occurs at
$j=4038$, $\ell=4639$ with pattern 1010101011. For example, with only
$T\le0$ imposed, $T=0$ at that pattern would instead give
$-(138/129)\cdot0.17071034\simeq-0.182620$ mag. We show all six
because they are correlated and selecting one after inspecting it
is unsafe.

| $j$ | $\ell$ | $\lambda$ | From $C-m$ | From printed $d$ | Working SD |
|---|---|---:|---:|---:|---:|
| 2442 | 4424 | 1.550562 | −0.113472 | −0.112315 | 0.319256 |
| 2442 | 4639 | 1.104000 | −0.194312 | −0.194544 | 0.239633 |
| 4038 | 4424 | 1.483871 | +0.125065 | +0.123871 | 0.329815 |
| 4038 | 4639 | 1.069767 | −0.019837 | −0.021721 | 0.249724 |
| 5643 | 4424 | 2.090909 | +0.028545 | +0.028364 | 0.375035 |
| 5643 | 4639 | 1.352941 | −0.120647 | −0.122059 | 0.252272 |

The final three columns use magnitudes. Printed $d$ includes separately
rounded corrected distances. $C-m$ is the direct calculation.

The [precision calculation](PRECISION.md) also tests all 45 directions
simultaneously. It gives a stronger power guarantee with a controlled
false-alarm probability.

### Can fewer galaxies work?

Four is the minimum for a single linear contrast with a strictly signed
response over these 45 possibilities. The singleton with only NGC 7250
responding among the ten requires its coefficient to be positive.
Set that coefficient to one. The filter weights must sum to zero
separately. Using only F444W fails by the two-pattern argument below.
Using both filters takes at least two galaxies per filter. With four
galaxies, the other F444W member has coefficient −1. It cannot be M101
because a pattern with just NGC 7250 and M101 responding would then
have zero signal. Hence it must be NGC 4536.

For each of the 21 possible F356W pairs the two remaining coefficients
are fixed by colour cancellation. Exactly **nine** choices retain a
strict sign. Six preserve at least a full step, as tabulated above.
The other three use NGC 3972 instead of a guaranteed control. In the
order $j=2442,4038,5643$, their least response factors are 0.285,
0.299 and 0.188 to rounding. These claims concern the printed coordinates.
The independent test checks all 385 nonempty subsets of up to four hosts.

## Best single signed comparison

Fix the benchmark shift $C_*=11.25\log_{10}(1.032)$ mag in the
37-host calibration. As in [the host bound](TARGETS.md), use a 15%
enhancement cap, three screened anchors, a single field rule and
the original interval widths. Use the same five host weight vectors.
No outcome cut on these ten pairs enters the design.

For any proposed binary pattern on the ten, put the nonresponders and
anchors at their upper field limits. Take their smallest upper limit
as the threshold. Put every other galaxy at its lower limit. This
maximizes the active set for that pattern. Reject the pattern for a
field if even this misses a required responder. All host weights are
positive. Hence the largest feasible responding weight $W_u$ is obtained
at one of these corners. The [45 possible patterns](colour_patterns.csv)
are all attainable at the benchmark. The bit string in each row follows
the host order below. An independent sweep over upper endpoints checks
the enumeration, including the possibilities with NGC 7250 screened.

For each pattern, the smallest possible force enhancement is
$x_u=1.032^{1/W_u}-1$. The smallest $s_u$ follows by substituting $x_u$
in $A=11.25\log_{10}(1+x)$ and the [tip law](target.plumb.in). Both $A$
and $-T$ increase on this domain. Smaller $W$ can only help a contrast
whose signed response is positive for every pattern.

Use $V=\mathrm{diag}(a_i^2+b_i^2)$ as a **working metric**, with the
host errors of the [paired reduction](../stellar_reductions/README.md#what-the-subtraction-keeps).
Any common zero-point covariance drops out. The supplied $b_i$ are
errors on reduced distances and already include some colour terms.
The true joint error law of $C,m,k$ is unknown. For the power calculations
only $z$ is random. Conditional on the fixed design and selection, assume

$$
 z\sim N(Xb-su,V),\qquad b\in\mathbb R^3,
$$

with $s=0$ under the null and $s\ge s_u$ under the alternative.
The nuisance coefficients can differ between the two. Neither the mean
law nor the conditional covariance follows from the cancellation identity.
For example, if only F115W has measurement error $e$, then
$k=k_{\rm true}+e$. With true tip slope $\beta$, projection against
measured colour leaves $(\beta-1)c^Te$ even at zero force. An error
of $+0.010$ mag at NGC 7250 alone would induce $-0.01863$ mag in the
ten-host contrast below at $\beta=-0.863$. Half-digit rounding tests
cannot bound such errors. If the calibration rival can have the same
host-dependent mean shift as the force, the distributions can coincide
and no test can guarantee power above its size.

Maximize the worst signed separation over $c$ with $X^Tc=0$,

$$
 D_*=\max_{c\ne0,\ X^Tc=0}\min_u\frac{s_u c^Tu}{\sqrt{c^TVc}}.
$$

| Host | Coefficient | Host | Coefficient |
|---|---:|---|---:|
| M101 | +0.0467567209 | NGC 4424 | −0.5447921506 |
| NGC 1365 | −0.1067254172 | NGC 4536 | −1.0467567209 |
| NGC 2442 | +0.4177833574 | NGC 4639 | −0.7166613430 |
| NGC 3972 | −0.0781034906 | NGC 5643 | +0.7393526632 |
| NGC 4038 | +0.2891463808 | NGC 7250 | +1.0000000000 |

These coefficients give $c^Tz=-0.072343$ mag and working SD
$0.214433$ mag. Using the published corrected differences gives
$-0.073128$ mag. With the extra digits of the colours reconstructed
from the plotted points, $c^Tk=0.00083310$ mag. In the
[two nonlinear refits](../stellar_reductions/colour_transfer.csv)
the uniform injection leaves −0.531 and −0.577 millimagnitudes in
this contrast. Both are accounted for by the unrounded colour term
to within $10^{-8}$ mag. Exact cancellation requires using the same
colours in the weights and application. Physical colour errors remain.

### Lower and upper certificates

- For the displayed $c$, the three nuisance products vanish exactly
  at the printed coordinates. Each of the 45 products $s_uc^Tu$ exceeds
  $1.2744059$ times the working SD.
- For any nonnegative mixture $p_u$ of unit sum put
  $g=\sum p_u s_u u$. The minimum standardized response cannot exceed
  its weighted mean. For any vector $b$, Cauchy–Schwarz bounds this
  mean by $\|V^{-1/2}(g-Xb)\|$. The five nonzero weights in the
  [pattern table](colour_patterns.csv) are in billionths.
  With $b=(-0.079466602,0.098390989,0.081943654)$ even the outward
  bound on the norm is below $1.2744061$. The mixture is a proof
  device. It assigns no probabilities to the physical models.
- Thus $1.2744059<D_*<1.2744061$. For a one-sided Gaussian test reject
  when $-c^Tz/\sqrt{c^TVc}>\Phi^{-1}(0.995)$. The best worst-case
  power of this class lies between **9.6556% and 9.6558%**.
- A separate upper bound applies to **any** size-0.005 test, including
  nonlinear tests of these ten quantities with unrestricted nuisance
  coefficients. The pattern with only NGC 7250 responding among the
  ten is attainable at $x\simeq0.0514502450$ (strictly between
  0.051450245016 and 0.051450245020). With
  $b=(0.685706707,-0.478951842,-0.004465626)$ the distance to one
  permitted null is below 1.667956. The most powerful test of these two
  simple Gaussian means has power below **18.1974%**. The unrestricted
  test must handle this pair too. This ceiling does not apply to a
  different experiment with external constraints on the colour law.
  [Four alternatives](NONLINEAR.md#upper-bound-for-every-test) give
  the tighter 15.4829% ceiling stated above.

### Why two free slopes break the signed test

If the two filters have separate slopes, also require $c^T(kq)=0$.
There are only three F444W galaxies. Their two cancellation conditions
give $c_{\rm M101}=-(0.138/0.026)c_{7250}$. The pattern with NGC 7250
alone requires $c_{7250}>0$. The pattern with NGC 7250 and M101 alone
then has negative response. Both occur in the enumeration before any
paired outcome cuts. This rules out a single uniformly signed linear
contrast against that larger nuisance class. [Several directions
together](PRECISION.md#how-much-does-missing-covariance-cost) still
attain 90% guaranteed power at the precision of 50 independent
ten-host vectors under the diagonal working covariance.

## Reproduction

Use the [inputs and environment](README.md#reproduction), the same
source checkout and an empty output directory. Set PP_INPUTS to the
raw input directory. No astronomical outcomes are downloaded here.

~~~sh
export PP_INPUTS PLUMB_SOURCE
python -B -m unittest -v test_colour
python -B colour.py "$PP_INPUTS" "$WORK" --plumb "$PLUMB" --source "$PLUMB_SOURCE"
python -B colour.py "$PP_INPUTS" "$WORK" --plumb "$PLUMB" --source "$PLUMB_SOURCE" --replay
~~~

[Python](colour.py) verifies the source pins, field ordering, combinations,
exact rational products and nuisance projections. It supplies outward
bounds to [Plumb](colour.plumb.in), which checks the stellar brackets,
nuisance cancellation, observations, variance and both kinds of ceilings.
The [reviewed lock](colour.lock) binds the generated inputs. All 12
expectations include an intentional conflict and two refusals.
[Tests](test_colour.py) rederive the support, solve the optimization
independently, perturb the data and check the nonlinear injections.
Gaussian tails use [rational CDF enclosures](../stellar_environment/power_bounds.py).
No individual-galaxy residual acceptance rule is introduced.
