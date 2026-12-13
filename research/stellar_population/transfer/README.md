# Can published distances determine the effect of a stellar perturbation?

**At the same background, two linear reductions give opposite answers to
the calibration check.** Both reproduce all 37 Pantheon+ `CEPH_DIST` values,
respond identically to every R22 design column and have **the same 37 by
37 distance covariance**. They even allow the same independent remainder
for each full 1,701-curve covariance. One gives 9.01965 against the limit
9. The other gives 7.86972. The other seven primary scores are identical.

This is a retrospective counterexample. Both operators were constructed
using existing outcomes. Nothing here identifies the production operator,
changes the frozen study or excludes a physical theory over its parameters.
Only one background and the positional covariance convention are used in
this comparison.

## What changes

Start with the [central injection](../INJECTION.md), the [R22 to Pantheon+
crosswalk](../CROSSWALK.md) and the [reference audits](../central/README.md).
Keep the 1,555 responding Cepheids in 28 hosts, second crossings, measured
periods, gain $g=0.013016833994011608$ mag, supernova physics, sample,
nuisance design, host assignment and positional covariance fixed. The
input brightening is positive for a decrease in apparent magnitude.
Reducing a host distance increases the inferred supernova intercept by
the same number of magnitudes. Use $w$ for the host weights of the
**marginal** 77-curve intercept in `STAT+SYS` throughout.

| Response at this gain | $C$ (mag) | Calibration $\chi^2$ | Limit 9 |
| --- | ---: | ---: | --- |
| Direct R22 non-SN GLS | 0.04800000 | 8.43492 | clears |
| Lower construction | 0.04502016 | 9.01965 | fails |
| Upper construction | 0.05098019 | 7.86972 | clears |
| Worst with every host correction nonnegative | 0.04522008 | 8.97980 | clears |
| Constant coefficient 4.5 on the same hosts | 0.04494684 | 9.03428 | fails |

The last row fixes the gain. The [constant step in the separate
comparison](../central/README.md) instead adjusts its gain to reach
$C=0.048$ mag. A constant change within each host lies in the column
space of the design, hence has the **same** transfer through all the
operators considered here. It is the variation from star to star that
makes this question relevant. The [host table](responses.csv) gives
the 37 corrections and weights.

The original background has $M_B=-19.3843203$ mag. With the positional
intercept $m=-19.24888454008$ mag and variance $v=0.00090635267135$
mag², the score is $(m-M_B-C)^2/v$. In this range the check clears
exactly when $C\ge m-M_B-3\sqrt v=0.045118684885\ldots$ mag.

## A sharp linear bound

Whiten the 3,138 non-SN equations using the released R22 covariance.
Let $X$ be the resulting full-rank 3,138 by 45 design, $z$ the whitened
observations, $s$ the whitened brightening and $H$ the selector of the
first 37 fitted parameters. The GLS operator is
$P=H(X^TX)^{-1}X^T$. Write $d$ for the 37 released distance centres.
Consider *fixed linear maps* $Q$ with

$$
QX=H,\qquad Qz=d .
$$

The first equality requires unbiased response for **all** model
coefficients. The second matches the printed centres exactly. Allowing
rounding intervals would enlarge the class. These conditions do not
impose minimum variance. Under the same true covariance, requiring the
GLS minimum $QQ^T=PP^T$ would force $Q=P$, which misses the centres.

Assume that the distance noise contributes only to the 77 calibrator
rows and is uncorrelated with all remaining errors. Write $A$ for the
77 by 37 host incidence matrix and $J$ for embedding these rows in the
full table. For each of the two symmetrized release matrices $B$, require
$B-JAQQ^TA^TJ^T\succeq 0$. This allows a different independent remainder
for each covariance description. We do not impose an additive independent
split between the two descriptions or treat their difference as a new
covariance. No measurement of this decomposition is available.

Apply the Schur complement to the other 1,624 rows to obtain
$B_* = B_{cc}-B_{co}B_{oo}^{-1}B_{oc}$. Whiten $A$ by $B_*$. The
matrix inequality says its product with $Q$ has operator norm at most
one, equivalently $QQ^T\preceq(A^TB_*^{-1}A)^{-1}$. Marginal calculations
below drop the conditioning term for comparison only.

Set $e=(I-\Pi_X)z$, $\delta=d-Pz$ and

$$
 Q_0=P+\delta e^T/(e^Te),\qquad Q=Q_0+U .
$$

Every admissible $U$ has $UX=0$ and $Ue=0$, so $QQ^T=Q_0Q_0^T+UU^T$.
Let $K=(A^TB_*^{-1}A)^{-1}-Q_0Q_0^T$, which is positive definite
in each calculation, and $r=(I-\Pi_{[X,e]})s$, with
$\|r\|=0.18428394\ldots$. The host response $a=Qs$ lies in

$$
 (a-a_0)^TK^{-1}(a-a_0)\le r^Tr,\qquad a_0=Q_0s .
$$

Indeed $Ur=a-a_0$ and $UU^T\preceq K$. Conversely
$U=(a-a_0)r^T/(r^Tr)$ attains every such point. This **same** $U$ works
for any number of envelopes satisfied by the point. In particular
$C=w^Ta$ has endpoints $w^Ta_0\pm\|r\|\sqrt{w^TKw}$ for each envelope.

| Covariance required | Least $C$ (mag) | Greatest $C$ (mag) |
| --- | ---: | ---: |
| `STATONLY` calibrator block | 0.044825522 | 0.051174827 |
| `STATONLY` full matrix | 0.044863317 | 0.051137032 |
| `STAT+SYS` calibrator block | 0.044573881 | 0.051426468 |
| `STAT+SYS` full matrix | 0.044782637 | 0.051217711 |

Using full `STATONLY` for $K$, the script verifies **both** endpoints
also satisfy full `STAT+SYS`. The joint interval is therefore exactly
the second row under these premises. For an interior construction take

$$
 Q_\eta=Q_0+\eta\frac{Kw}{\sqrt{w^TKw}}\frac{r^T}{\|r\|},
 \qquad \eta=\pm0.95 .
$$

The additional covariance depends on $\eta^2$ only. Each remaining
conditional block has smallest eigenvalue above 0.0006 mag². The tests
also factor the *full* 1,701 by 1,701 remainders without a Schur reduction.

## How much signed response matters

All nine screened hosts have **negative fitted corrections** in the
lower example, ranging from −0.004795 to −0.000166 mag. These hosts
received zero stellar perturbation. Fitted nuisance coefficients can
move other hosts. Nonnegativity of the fitted corrections is an additional
premise.

Impose $a_i\ge -b$ on screened hosts, $a_i\ge 0$ elsewhere and minimize
$w^Ta$. Let $S=\|r\|^2K$. For the active set $I$ take $d_I$ here to mean
the active floors minus $a_{0,I}$. Write $G=S_{:,I}S_{II}^{-1}$,
$V=S-GS_{I,:}$. Completing the square on this slice gives

$$
 \alpha=\sqrt{\frac{1-d_I^TS_{II}^{-1}d_I}{w^TVw}},\qquad
 a=a_0+Gd_I-\alpha Vw .
$$

The nonnegative multipliers $w+S^{-1}(a-a_0)/\alpha$ vanish on free
coordinates. These conditions, floor feasibility and complementarity
give a global supporting plane. The code checks them and verifies the
second full covariance directly. At $b=0$ all nine floors bind. Increasing
$b$ allows a smaller aggregate correction. The minimum touches the
limit at **0.000658201 mag**. At 0.0005 mag the minimum still clears.
At 0.0007 mag it fails. A separate numerical optimizer uses all 37
coordinates and both ellipsoids without the proposed active set.

The [host covariance calculation](STRUCTURE.md) tests two further
premises. Assigning all statistical cross-host errors to the distances
still allows a reversal. Transferring the R22 host standard errors to
Pantheon+ within their printed precision would prevent one. Neither
premise is established by the combined covariance alone.

## Replay and evidence boundary

Run in this directory with the [pinned source files](../README.md#sources-and-replay),
the [crosswalk inputs](../CROSSWALK.md#replay) and the installed standard
data. Use a fresh output directory.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export PLUMB_BIN=$(command -v plumb)
work=$(mktemp -d)
python -B -m unittest -v test_operators
python -B operators.py "$R22_INPUTS" "$PP_INPUTS" "$work" --plumb "$PLUMB_BIN"
python -B operators.py "$R22_INPUTS" "$PP_INPUTS" "$work" --plumb "$PLUMB_BIN" --replay
~~~

[Python](operators.py) reconstructs the inputs, operators, feasibility,
scores and bounds with floating-point linear algebra. The derivation is
analytic. Its numerical evaluations carry no interval guarantee.
[Plumb](checks.plumb) checks the rounded scalar boundary, two interior
points and an out-of-domain refusal. It also [audits both points](response.plumb)
against the locked full primary scope. The audit price of three covers
one transfer parameter and two supplied constants. It omits the stellar
and distance calculations that produced those constants. A physical
claim would need the keyed distance response, underlying measurement
covariance and a refit under the actual selection and nuisance rules.
