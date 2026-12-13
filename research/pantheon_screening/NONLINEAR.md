# How much power can any test get from one vector?

At size 0.005 the best achievable worst-case power is **between 15.2467%
and 15.4829%** in the [fixed-colour experiment](COLOUR.md). A single
signed linear contrast gives 9.66% and the [45 directional tests](PRECISION.md)
guarantee 13.09%. Here one fixed nonlinear rule gives the lower bound.
Four feasible alternatives give the upper bound even for randomized tests.
The remaining gap is less than 0.2362 percentage points. The exact optimum
is unknown.

## What is repeated

One draw supplies the ten differences $z_i=C_i-m_{115,i}$ in magnitudes.
Fix the printed colours $k_i$, archival F444W flags $q_i$, galaxies,
membership, reduction and selection. Put $X=[1,k,q]$. Assume

$$
 H_0:\ z\sim N(X\eta,V),\qquad H_1:\ z\sim N(X\eta-su,V),\qquad
 V_{ii}=a_i^2+b_i^2,\quad V_{ij}=0\ (i\ne j).
$$

The [two error columns](../stellar_reductions/pairs.csv) are working
scales. The nuisance vector $\eta$ ranges freely over $\mathbb R^3$ under
each hypothesis, separately for every alternative. Size must hold for
every null $\eta$. The minimax value is the supremum over all such
tests of their infimum of power over $\eta$, masks $u$ and feasible $s$.

Use the [45 masks](colour_patterns.csv) from the [same field and weight
calculation](COLOUR.md#best-single-signed-comparison) before any outcome
cut. These are patterns on the ten hosts after maximizing the responding
weight of all 37. Retain the five weight vectors, original field boxes,
one threshold, three screened anchors and 15% enhancement cap. Require the
calibration shift $A(0.032)$ and use the normalized tip response

$$
 A(x)=11.25\log_{10}(1+x),\quad
 T(x)=2.5\log_{10}\!\left(\frac{1-0.04663(1+x)^{8.389}}{0.95337}\right).
$$

Transfer the Cepheid response to this sample and shift both tip bands
equally so colour stays fixed. At the maximum attainable weight $W_u$,
$x_u=1.032^{1/W_u}-1$ and $s_u=A(x_u)-T(x_u)$. This minimizes $s$ since
$A$ increases and $T$ decreases on $[0,0.15]$. The log argument stays
positive even replacing 8.389 with 9. The checked brackets are
$\ell_u<s_u<h_u$, the columns `t_lo` and `t_hi`. The upper proof needs
attainability of $s_u$, while the lower proof covers **all** $s\ge\ell_u$.

These assumptions concern a hypothetical repeat. Cancellation works even
when nuisance coefficients applied through $X$ were estimated on the
same stars. It does not establish a conditional Gaussian law for $C-m$
at measured colour. Colour errors shared with F115W, separate filter
slopes, environmental offsets, cross-host errors or changes in selection
could change the answer. The galaxies were used for development. No
observed contrast enters this calculation.

## A decision using four scores

The [rule](nonlinear_rule.py) fixes the following integer columns in
the order of the [colours and filters](../stellar_reductions/tip_fields.csv).

| Host | R | Y | B | C |
|---|---:|---:|---:|---:|
| M101 | −32628 | −31389 | −32391 | 81240 |
| NGC 1365 | 77965 | −27013 | 9486 | 13141 |
| NGC 2442 | −14718 | 22923 | 33799 | 19992 |
| NGC 3972 | −25859 | −15934 | 34903 | −5960 |
| NGC 4038 | −9169 | 16122 | 7469 | −459 |
| NGC 4424 | 11552 | −13356 | −24797 | −7815 |
| NGC 4536 | 1701 | −21170 | 9131 | −95938 |
| NGC 4639 | 174 | −19797 | −55276 | −20573 |
| NGC 5643 | −39945 | 37055 | −5584 | 1674 |
| NGC 7250 | 30927 | 52559 | 23260 | 14698 |

Keep the first column $r$. Replace **each** other column $d$ by
$d-r(r^TVd)/(r^TVr)$. For every resulting column $c$ the score is
$-c^Tz/\sqrt{c^TVc}$. All four satisfy $c^TX=0$ exactly. Their null
variances are one. $R$ is independent of $(Y,B,C)$ by Gaussianity and
zero covariance. The latter three remain correlated.

Let $f$ interpolate the 41 heights `HEIGHTS` in [the rule](nonlinear_rule.py),
divided by $10^9$, at $R=-5,-4.75,\ldots,5$. Continue the first and last
segments linearly without clipping. The slopes decrease strictly, so
$f$ is the minimum of the 40 extended lines.

**Reject if** $Y>f(R)$, $B>3.679$ **or** $C>3.708$.
Always apply all three conditions. No latent mask, fitting or threshold
selection is needed. `read_design().reject(z)` accepts ten rational inputs
in the displayed order and handles strict comparisons by signed squaring.

## Lower bound on power

Under the null add the primary rejection probability and the two marginal
upper tails. This union bound gives size **below 0.004991730**. At each
$\ell_u$, keep just the primary event and one auxiliary event to bound
power from below. For each auxiliary, subtract its cutoff from a lower
bound on its mean. Keep the larger margin. Dropping the other event can only
reduce the probability of rejection.

For $D=B$ or $C$ with cutoff $d$, write $\rho=\mathrm{corr}(Y,D)$.
The score means $\mu$ come from applying the normalized columns to
$\ell_u u$. At height $y$ let $[l(y),r(y)]$ be the section of
$y\le f(R)$. Acceptance of both retained inequalities has probability

$$
 \int \phi(y-\mu_Y)
 [\Phi(r(y)-\mu_R)-\Phi(l(y)-\mu_R)]
 \Phi\!\left(\frac{d-\mu_D-\rho(y-\mu_Y)}{\sqrt{1-\rho^2}}\right)dy.
$$

Here $\phi$ and $\Phi$ are the standard normal density and CDF.
Omit the last factor for null primary acceptance. Above the peak there
is no section. Below $y=-9$ the contribution is less than $10^{-14}$
because every $\mu_Y\ge-1$. The inverse endpoints are affine between
successive vertex heights. The code checks both endpoints against every
line at both ends of each interval. Affinity then covers its interior.

On each piece apply composite Simpson with even subinterval count and
step $\Delta$. Put $L=2+\max(|l'|,|r'|)$. The last CDF argument has
absolute slope below one since $2\rho^2<1$. Fourier inversion bounds
$\sup|\phi^{(j)}|$ by $E|G|^j/\sqrt{2\pi}$ for standard normal $G$.
This is at most 1.2 through order four and below one through order three,
using $E G^2=1$, $E G^4=3$ and Cauchy–Schwarz. Thus $\Phi$ and its first
four derivatives are bounded by one. The product rule on the difference
of two products bounds the fourth derivative by $2.5L^4$. Charge the
piece length times $2.5(L\Delta)^4/180$ for quadrature. Keep $L\Delta$
at most 0.05 for the null and 0.1 for alternatives. Enclose samples on
a $10^{-11}$ grid, rounding null acceptance down and alternative acceptance
up. The largest certified acceptance bound
comes from `1000000001`, giving power **above 0.15246796**.

**Why larger signals are covered.** The full acceptance region is an
intersection of half-spaces. Its Gaussian probability $p(s)$ is log-concave
along each ray by [Prékopa's marginal theorem](https://arxiv.org/pdf/1404.5886#page=13).
Indeed the density with
affine mean times the indicator of this convex region is jointly
log-concave in the observation and $s$. We have
$p(\ell_u)<0.848<0.995\le p(0)$. For $s>\ell_u$,

$$
 p(\ell_u)\ge p(0)^{1-\ell_u/s}p(s)^{\ell_u/s},
 \qquad
 p(s)\le p(\ell_u)\left[p(\ell_u)/p(0)\right]^{s/\ell_u-1}.
$$

This argument needs no sign restriction on individual score responses.
The bracket endpoint itself need not be physically attainable.

## Upper bound for every test

Use one null with $\eta=0$ and the four positional-weight examples below
at their attainable $s_u$. In whitened coordinates for $-z$, choose each
alternative's $\eta$ to remove the projection onto $V^{-1/2}X$. This is
allowed by uniform nuisance coverage. Let $v_i$ be these projected
shifts computed first at $\ell_u$. Orthogonalize
$v_2-v_1,v_1-v_3,v_4-v_1$ in order and normalize. Removing these three
coordinates leaves a common vector whose length rounds to $h=1.3612230$.

| Mask | Proof weight | First three rounded coordinates $a_i$ |
|---|---:|---|
| `0000000001` | 0.64226 | (−0.8453750, 0.0753895, −0.4569502) |
| `1010101011` | 0.31372 | (1.2064039, 0.0753895, −0.4569502) |
| `0001000001` | 0.02737 | (−0.1524699, −1.8271471, −0.4569502) |
| `1000000001` | 0.01665 | (0.0323967, 0.6736469, 2.2719632) |

[Exact projections](repeats.py) and [square-root enclosures](nonlinear_bounds.py)
put each coordinate error below $10^{-7}$. Moving from $\ell_u$ to the
true $s_u$ costs less than $10^{-8}$ in Euclidean norm for each shift.
Two unit-covariance normals a distance $d$ apart have total variation
$2\Phi(d/2)-1$ by splitting at their perpendicular bisector. Thus the
cost in probability is below $0.4(2\cdot10^{-7}+10^{-8})<10^{-7}$.

In the rounded problem the remaining six coordinates have identical
independent laws. For the four retained coordinates $(x,y)$, independent
standard normals under the null, the mixture likelihood ratio is

$$
 L=g(x)e^{hy-h^2/2},\qquad
 g(x)=\sum_i p_i e^{a_i^Tx-\|a_i\|^2/2}.
$$

The weights $p_i$ serve only to bound the minimum by a weighted average.
For any test $0\le\psi\le1$ and $\lambda=16.06$, its rounded average
power is $E_0[\psi L]\le0.005\lambda+E_0[(L-\lambda)_+]$. Conditioning
on $x$, the last integrand becomes
$B(g)=g\Phi(h-t)-\lambda\Phi(-t)$ with
$t=h/2+\log(\lambda/g)/h$ for $g>0$ and $B(0)=0$.

[The ceiling calculation](nonlinear_ceiling.py) uses two convexity bounds.

1. As an expected positive part, $B$ is increasing and convex, so
   $B(g(x))$ is convex. Bound it by tensor products of linear secants on
   $[-7,7]\times[-8,8]^2$ with steps $1/16,1/10,1/10$. The nonnegative
   interpolation masses on $[a,b]$ are $(bM-J)/(b-a)$ and $(J-aM)/(b-a)$
   for $M=\Phi(b)-\Phi(a)$ and $J=\phi(a)-\phi(b)$. Outside the box use
   $B(g)\le g$ and add $2\Phi(\max_i|a_{ij}|-d_j)$ over the three
   coordinates with half-widths $d_j=7,8,8$.
2. Bound $B$ at each vertex by a scalar secant. At
   $g_*=\lambda e^{j/64}$ for $-640\le j\le640$ the crossing is exactly
   $h/2-j/(64h)$. Round $g_*$ down and $B(g_*)$ up, valid by monotonicity.
   Include zero and use $B(g)\le g$ beyond the last point. Round likelihood
   factors, vertex arguments, masses and excess bounds upward on a
   $10^{-19}$ grid. All subsequent sums and products use integers.

Including exterior mass and total variation gives the upper bound
$0.0803+0.074528482646762+0.000000017720143+0.0000001<0.154829$.

## Reproduction and limits of verification

From this directory use Python 3.12 with NumPy, SciPy and Astropy and
either the [study compiler](../../README.md) or Plumb 0.4.0. Set `PLUMB`
to its executable. Each binary needs its own fresh output directory.

~~~sh
WORK=$(mktemp -d)
python -B -m unittest -v test_nonlinear
python -B nonlinear.py "$WORK" --plumb "$PLUMB"
python -B nonlinear.py "$WORK" --plumb "$PLUMB" --replay
~~~

[The runner](nonlinear.py) verifies the two source hashes and reuses the
exact mask bytes and axis pinned by [the colour lock](colour.lock).
It relies on the earlier field enumeration and maximal weights. The
older signed response and mixture columns are unused. The [new lock](nonlinear.lock)
binds the [standalone module](nonlinear.plumb.in) and its generated
tables. No release downloads or observed scores are needed.

Plumb rechecks the 45 amplitude brackets, nuisance products, covariances,
boundary bends and budget arithmetic. The ten expectations include the
intentional conflict for a filter-specific slope and refusal for zero
variance. The receipt leaves `regime.fixed_design` and
`regime.external_probability` open. The integrations, projection and
rounding proofs, convexity and statistical arguments are external.
[The rational bounds](nonlinear_bounds.py) use integer square roots,
Machin's formula and consecutive odd and even Taylor polynomials for
$e^{-x}$, integrating them for the normal CDF. All term recurrences
round outward at scale $10^{55}$. The normal tail and density beyond
eight are each below $10^{-14}$. The probability tables round outward
to 15 decimal places before Plumb adds the individual errors.

[Independent numerical tests](test_nonlinear.py) integrate over $R$
using Gaussian correlation derivatives for the other three scores.
They give full-rule size about 0.004965 and minimum power about 0.152500
at the lower endpoints. Least squares, QR and Gauss–Hermite quadrature
give about 0.154665 for the likelihood bound using bracket midpoints.
These are cross-checks only. The reported guarantees use the outward
bounds above. Both compilers reproduced receipt body SHA-256
`94a69fff7467ce9d6e4578fac25baf43eedea2d2609cc4a5e6ce3e3399b07313`.
