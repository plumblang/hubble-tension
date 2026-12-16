# An independent proof of the background bound

Within the declared finite eight-node distance model and affine acoustic
compression, **every** successful positional fit requires a correction
strictly above **0.04511842 mag**. A fit at **0.0451184949 mag** clears
all eight cuts. The low response of **0.045020159829 mag** fails even
with the background free. The corresponding high response passes at the
[shared point](../reconstruction/README.md). A different covariance
attachment changes the question.

Here is a proof of the implication used by
[the background calculation](../background/README.md). It uses a finite
difference and two logarithm inequalities in place of a Taylor theorem.
Lean verifies the implication. Plumb and a separate interval calculation
check the numerical hypotheses. The original Plumb receipts still list
`math.supporting_plane`. They make no automatic link to this external
Mathlib proof.

## Scores, signs and units

With positive definite covariance $S$ the solved residual $u$ satisfies
$Su=e$. If $u^TSu\le B$ then positivity on $Bw-(w^Te)u$ implies
$(w^Te)^2\le B w^TSw$. [Score.lean](formal/Support/Score.lean)
uses this directly. In the shape cut $e=y-\mu-M_B\mathbf1$ in mag,
$B=40$, and $\sum w_i=-1$. Thus

$$M_B\le w^T(\mu-y)+\sqrt{40w^TSw}.$$

For the ladder $e=m-(M_B+C)$, with variance $v$ in mag² and limit
9. This yields $C\ge m-M_B-3\sqrt v$. Correlation between cuts does
not invalidate a necessary condition on each marginal. The joint
diagnostic uses the complete cross block separately.

[Acoustic.lean](formal/Support/Acoustic.lean) uses the actual affine
prediction, measured centre and all nine covariance entries in
$(\theta_*,\omega_b,\omega_{bc})$ order. The first row of its inverse
Jacobian is $(1,-\theta_b,-\theta_{bc})/\theta_h$. In particular the
angular pivot is 0.0104102693761 while the observed angle is 0.01041027.
Project onto $h,\omega_{bc}$, with centre $p_0$ and covariance $V$.
The score 9 implies $(a^T(p-p_0))^2\le9a^TVa$ for every $a$.
This retains the signed off-diagonal of $V$.

## A finite change in log distance

At the proposed point let $m_c=\omega_{bc}+\nu$, with the model's fixed
neutrino term. At each quadrature node $F_j=(1+z(1+t_j)/2)^3-1\ge0$
and $D_j=h^2+m_c F_j$. [Distance.lean](formal/Support/Distance.lean)
rewrites the late luminosity distance from $H_0=100h$ km/s/Mpc in Mpc,
including $1+z$. It converts the modulus to magnitudes relative to 10 pc.
The varying part is $(5/\ln 10)\ln\sum_j\omega_j/\sqrt{D_j}$.
All nodes use the same redshift of their bin.

Write $(x,z')$ for the displacement in the two background coordinates,
$r$ for its norm in the inverse projected covariance, and
$\pi_j\propto\omega_j/\sqrt{D_j}$ for normalized positive weights.
[Ellipse.lean](formal/Support/Ellipse.lean) gives $r\le6$,
$|x|\le0.00592r$ and $|z'|\le0.001221r$. Suppress the node index and set

$$t=(2hx+Fz')/D,\qquad u=x^2/D,\qquad v_*=\sqrt{1+t+u}.$$

Since $h\ge0.69$ and $m_c\ge0.138$ at the submitted point,
$|t|\le0.0172r$ and $0\le u\le0.00008r^2$. With $v_0=\sqrt{1+t}\ge0.946$,

$$
\frac1{v_*}-1+\frac t2\le
\frac{v_0+2}{2v_0(1+v_0)^2}t^2\le0.412t^2,\qquad
v_*\le1+\frac{t+u}2 .
$$

The distance ratio is $R=\sum\pi_j/v_{*j}$. Use
$1-1/R\le\ln R\le R-1$ and $1/R\le\sum\pi_j v_{*j}$. This proves

$$\left|\ln R+\sum\pi_j t_j/2\right|\le0.000122r^2.$$

[Change.lean](formal/Support/Change.lean) proves both sides, which
[Shape.lean](formal/Support/Shape.lean) needs because the 20-bin contrast
has both signs. Multiplication by $5/\ln10<2.18$ and the absolute
weight sum below 1.8 gives a remainder smaller than $0.001r^2/2$ for
$r>0$, and zero at $r=0$. A slope error of $10^{-7}$ in each coordinate
adds at most $0.044\times10^{-7}$ mag.

## Finish the bound

Let $\delta=p_*-p_0$, $\lambda=V^{-1}\delta$, $Y$ be the height bound
at $p_*$, $a$ the submitted slope and $k=0.001$. Expanding $r^2$ and
maximizing the remaining linear expression over the projected ellipse
gives the following ceiling in mag.

$$
Y-a^T\delta+\frac k2(9+\delta^T\lambda)
+3\sqrt{(a-k\lambda)^TV(a-k\lambda)}+0.044\times10^{-7}.
$$

[Bound.lean](formal/Support/Bound.lean) combines the implications,
[Positional.lean](formal/Support/Positional.lean) verifies the
numerical ceiling and ladder gap and [Mapped.lean](formal/Support/Mapped.lean)
checks the analogous sensitivity bounds with an explicit premise on
the minimum mean. No claim of optimiser success enters.

| Quantity | Positional | Candidate |
|---|---:|---:|
| Plane height at the pivot (mag) | −19.384320058701 | −19.385116331068 |
| $h$ slope | 2.647014653944 | 2.634928489981 |
| $\omega_{bc}$ slope | 1.236066778439 | 1.266007245568 |
| Outward ceiling (mag) | −19.38432004 | −19.38511631 |
| Necessary correction strictly above (mag) | 0.04511842 | 0.04219305 |
| Feasible correction (mag) | 0.0451184949 | 0.0421931262 |

## Verification boundary and replay

[instantiate.py](instantiate.py) inserts all 20 redshifts, means and
weights, the full covariance and all eight nodes and weights into two
Lean theorems. The remaining numerical hypotheses are the log scale,
neutrino lower bound, plane height and two slope enclosures.
[limits.plumb](limits.plumb) and the [original modules](../background)
check these quantities. [point.py](point.py) rechecks them from the
locked files using exact FLINT rationals and 192-bit Arb balls. It
checks all leading principal minors, inverts the full acoustic map,
computes the neutrino term from SI inputs and repeats both fits' three
critical scores. The Plumb witnesses independently check the other five.
[Negative controls](test_proof.py) include reversed weights, a permutation
preserving their sum, wrong covariance, a missing lock and mismatched
attachment. A deliberately insufficient quadratic coefficient fails a
sufficient inequality. A zero logarithm argument is refused.

Residual trust includes the correspondence between the source models
and these formulas, coefficient extraction, the Plumb checkers, Arb,
the Lean kernel and imported Mathlib. No source of the stellar transfer
is inferred. The result bounds only the stated GL8 and affine model.
A quadrature bound for a continuum theory or a uniform error allowance
for an exact acoustic model would require a different argument.

First run [the background replay](../background/README.md#verification-boundary-and-replay)
with Plumb `2c57ef83`. Set `BACKGROUND` to its trial directory. Use
Python 3.11 with `python-flint==0.8.0` and Lean 4.30.0 with Lake.
Stage [the pinned Lake project](formal/lake-manifest.json) outside
the study and populate the Mathlib cache once. In this directory run

~~~sh
D=$(mktemp -d)
cp -R formal "$D/formal"
(
  cd "$D/formal"
  lake exe cache get Mathlib.Analysis.SpecialFunctions.Log.Basic \
    Mathlib.Tactic.Linarith Mathlib.Tactic.FieldSimp Mathlib.Tactic.Positivity \
    Mathlib.Tactic.Ring Mathlib.Tactic.NormNum Mathlib.Tactic.FinCases \
    Mathlib.Algebra.Order.BigOperators.Ring.Finset Mathlib.Algebra.BigOperators.Fin \
    Mathlib.Data.Fin.VecNotation
)
PLUMB_SOURCE="$PLUMB_SOURCE" python -B -m unittest -v test_proof
python -B certify.py "$PLUMB_BIN" "$PLUMB_SOURCE" "$BACKGROUND" "$D/formal" "$D/check"
~~~

[certify.py](certify.py) checks the pinned inputs, replays the two
Plumb point receipts and the independent limits, then compiles 12 Lean
files in a fresh directory. Both concrete results depend only on
`propext`, `Classical.choice` and `Quot.sound`.
