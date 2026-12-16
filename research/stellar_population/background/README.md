# How much calibration can the background absorb?

**Even after refitting the background, the published positional reduction
requires more than 0.04511842 mag.** The two low-response
[distance operators](../transfer/README.md) give 0.04502015983 and
[0.04510171459 mag](../transfer/STRUCTURE.md). Neither can clear all
eight cuts by moving to another allowed background. Each has a
higher-response counterpart that clears the cuts at an explicit point.
The distances alone do not identify the operative response.

Here $C$ enters only the ladder prediction $M_B+C$. Keep the fixed flat
background, Gaussian reductions and eight separate budgets in the
[central study](../central/README.md). Every cut must hold at the same
parameters. We seek the infimum of $C$ for numerical agreement.

| Assignment | Necessary $C$ strictly above (mag) | Feasible $C$ (mag) | Audit status at point |
|---|---:|---:|---|
| Published positional | 0.04511842 | 0.0451184949 | Accommodation |
| Historical forward map | 0.04219305 | 0.0421931262 | Accommodation |
| Survey-compatible maps | 0.02504750 | 0.0250475729 | Unresolved |
| Continuous extra errors | 0.01456443 | 0.0145645068 | Unresolved |

Each gap is less than $8\times10^{-8}$ mag. The lower bound applies
to **every** map in the row. The witness uses the smallest attainable
calibrator mean. The last two rows still lack a resolved baseline
verdict despite complete empirical agreement at the point. The native
search's work limit and the frozen campaign results are unchanged.

The [assignment calculation](../../pantheon_screening/ATTACHMENT.md)
defines the last three rows. They share the reprojected 20-bin shape
and calibrator variance, with 1, 73,383,542,784 and 507,227,047,723,008
possible maps respectively. These alternatives are sensitivities. The
calculation cannot recover a missing physical identifier.

## Supporting inequality

Use $p=(h,c)$, with $c$ the parameter `bc`. Let $y,S$ be the 20-bin
vector and covariance in the shape check. In magnitudes its residual
is $y-\mu(p)-M_B\mathbf1$. Given any fixed $w$ with $\mathbf1^T w=-1$,
Cauchy–Schwarz in the covariance metric and the shape limit 40 imply

$$
M_B\le g(p)=w^T(\mu(p)-y)+\sqrt{40w^TSw}.
$$

The sign follows by expanding the weighted residual. We chose $w$
from a precision-weighted residual near the limiting point and
normalized it exactly. Optimality of that choice is unnecessary.
For ladder mean $m$, variance $v$ and limit 9 we also need
$C\ge m-M_B-3\sqrt v$. It remains to bound $g$ on a set containing
every allowed background. Relaxing the other five cuts is safe in this
direction. Each explicit witness is then tested against all eight.

The three acoustic coordinates are affine in $h,b,c$ in this study.
Invert that map and project the covariance onto $(h,c)$ as in
[support.plumb](support.plumb). This gives $p=p_0+Ru$,
$\|u\|\le3$ and $V=RR^T$. The acoustic angle's observed centre differs
slightly from the expansion pivot. The projected centre includes this
offset. The diagonal bounds are $V_{hh}<0.00592^2$ and
$V_{cc}<0.001221^2$, hence $h>0.654$ and $c>0.138$.

For a fixed bin, the parameter-dependent part of its encoded modulus is

$$
\frac{5}{\ln 10}\ln\sum_j \omega_j D_j^{-1/2},\qquad
D_j=h^2+(c+\nu)F_j,\qquad F_j=(1+z(1+t_j)/2)^3-1 .
$$

Here $\nu$ is `flrw_massive_nu(1)` and the eight positive weights
and nodes are the standard GL8 rule. This bounds the encoded
quadrature. It supplies no accuracy claim for a different cosmology
or exact integration.

Along a unit direction in $u$, $D'/D$ is a convex combination of
$2h'/h$ and $c'/(c+\nu)$ because $F_j\ge0$. Its magnitude is less than
$q=0.0182$. Write $\ell=-\tfrac12\ln D$. Then $|\ell'|<q/2$ and

$$
\ell''=\tfrac12(D'/D)^2-D''/(2D),\qquad
0\le D''/(2D)\le(0.00592/0.654)^2<0.000083 .
$$

Thus $|\ell''|\le q^2/2$. The second derivative of the log sum is the
weighted mean of $\ell''$ plus the weighted variance of $\ell'$, with
weights proportional to $\omega_j\exp\ell_j$. Its absolute value is at
most $3q^2/4$. Since $\sum_i|w_i|<1.8$, the absolute directional
curvature of $g$ is less than $(5/\ln10)1.8(3q^2/4)<k=0.001$.

Take a tangent point $p_*$ inside the ball. Let $\delta=p_*-p_0$,
$y_*>g(p_*)$ and let $a$ approximate $\nabla_p g(p_*)$ with error
below $10^{-7}$ in each coordinate. The diameter in the sum of absolute
coordinate differences is less than $6(0.00592+0.001221)<0.044$.
Taylor's inequality on the segment from $p_*$ to $p$, followed by
maximizing the linear term on the ball, gives for $b_*=a-kV^{-1}\delta$

$$
M_B\le y_*-a^T\delta+\tfrac k2(9+\delta^TV^{-1}\delta)
       +3\sqrt{b_*^TVb_*}+0.044\times10^{-7}.
$$

The ceilings round outwards to $-19.38432004$ and $-19.38511631$ mag
for [positional](positional.plumb) and [mapped](mapped.plumb) shape
respectively. The latter calculation also subtracts $10^{-10}$ mag from
each rounded minimum before the ladder inequality. The verifier checks
the signs and gaps again against the unrounded calibration solutions.

## Verification boundary and replay

Plumb checks the inputs to the inequality, function values, derivatives
at the two points, curvature constants, final arithmetic, two low-response
conflicts, a third insufficient shift and a zero-variance refusal.
The derivation above remains an explicit `math.supporting_plane` premise
in these receipts. A separate [finite-change proof](../background_proof/README.md)
verifies the implication in Lean and checks its coefficients with Arb.
Python checks the assignment extrema, axes, source identities and
receipt targets. The tests cross-check the projected covariance,
derivatives and sensitivity to a changed shape input.

Use the [staged inputs](../../pantheon_screening/ATTACHMENT.md#reproduction),
a matching Plumb source checkout and an absolute executable path.
Run here with a fresh workspace for each executable.

~~~sh
export PP_DOMAINS="$PP_BUILDER/domains.csv"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
work=$(mktemp -d)
python -B -m unittest -v test_planes
python -B verify_background.py "$PLUMB_BIN" "$PLUMB_SOURCE" "$PP_INPUTS" "$PP_DOMAINS" "$work/trial"
python -B verify_background.py "$PLUMB_BIN" "$PLUMB_SOURCE" "$PP_INPUTS" "$PP_DOMAINS" "$work/trial" --replay
~~~

The three analytic modules give 18 expectations. Four further receipts
check the parameter assignments in [the proposal](point.plumb.in).
The study pin, packaged 0.4.0 and development build `40edd462` reproduced
all seven receipt bodies. No generated study replaces a campaign input.

Plumb `2c57ef83` also reproduced the 18 expectations and all four
witnesses on a fresh run and replay. [The input check](../../pantheon_impact/input_identity.py)
authenticates the complete new index of 121 axis roles and checks that
the remaining lock bytes match each archived scientific input exactly.
The receipts retain the actual compiler and library hashes. The tests
in [test_input_identity.py](../../pantheon_impact/test_input_identity.py)
reject a changed role, a changed covariance pin and a duplicate field.
