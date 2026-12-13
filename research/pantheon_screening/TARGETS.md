# Must any particular galaxy respond?

**For the benchmark shift, NGC 7250 must lie below the field threshold.**
If it stays screened, every allowed host together can supply at most
0.130756 mag of the required 0.153897 mag. At the printed field widths
it is the only one of the 37 hosts whose screening would make that shift
impossible for every rule. NGC 4424 and NGC 4639 must remain screened.
This gives a specific contrast to measure. It is conditional on the
response ceiling and the chosen environmental model. The observed
galaxies have already been used in development.

A smaller shift that satisfies all eight primary budgets can leave **all
ten** paired galaxies screened. The benchmark is a specified reference
point. The data allow other amplitudes. The calibration budget uses a
single fitted intercept. A nonuniform shift can fit that intercept and
still give large residuals across the 77 individual light curves.

## Assumptions and finite reduction

Take one [published proxy and cutoff](https://github.com/marcushogas/Distance-Ladder-Fifth-Force/blob/1028917584506d4c66692ef31cc0e664841c39b3/data/Table_I.txt)
for all galaxies, as in the [control calculation](../stellar_environment/README.md).
The Milky Way, LMC and NGC 4258 are screened. A host responds only
when its log field $p_h$ is **strictly below** a common threshold. These
are extra assumptions relative to [Högås et al.](https://arxiv.org/pdf/2512.14814v1).
Treat each reported marginal interval $[l_h,u_h]$ as part of one
rectangular uncertainty set. It has no established joint coverage.

Positive $A_h$ means a brightening of all Cepheids in host $h$ relative
to the anchors, or equivalently a true minus inferred modulus shift.
Hold membership, supernova luminosities, all other predictions, and the
linear calibration operator fixed. In the [Pantheon+ reduction](README.md)
the induced shift in the fitted absolute magnitude is
$C=\sum_h w_h A_h$. The $w_h$ sum the 77 light-curve weights
$V^{-1}1/(1^TV^{-1}1)$ by host. Some individual curve weights need not
be positive. All 37 host weights are positive in each assignment tested.

Use the positional covariance and, separately, all
[507,227,047,723,008 mappings](README.md#what-survives-without-a-calibrator-rounding-grid)
allowed by the two plotting columns, tied redshifts and continuous extra
errors under the specified metadata model. Within-host exchanges preserve
the host weight. Only two two-host ties mix labels, giving four alternative
weight vectors. Including the positional control gives five vectors
across 15 fields. The historical attachment of the covariance is still
unconfirmed. The positional order is the only one used in the example
campaign audits below.

Fix the benchmark $C_*=11.25\log_{10}(1.032)$ mag and impose
$0\le A_h\le A_{\max}=11.25\log_{10}(1.15)=0.682851$ mag. The ceiling
uses the [simplified Cepheid response](../stellar_calibration/README.md)
with a 15% force cap. The stellar calculations do not supply a universal
physical bound. The coefficient uses an approximate evolutionary
average. The stellar mass, chemical abundance, crossing state and
selection can matter.

## A sharp field argument

If all galaxies in $S$ must be screened, include the three anchors in
$S$. The largest possible responding set is

$$
 R(S)=\{h\notin S : l_h<\min_{a\in S}u_a\}.
$$

Attain it by putting the galaxies in $S$ at their upper limits and
the others at their lower limits, with the threshold equal to the
smallest upper limit in $S$. The box permits this corner. No probability
is assigned to it. Positive weights imply that the largest shift with
these galaxies screened is $A_{\max}\sum_{h\in R(S)}w_h$.

Write $U$ for the weight with only the anchors screened by requirement,
and $B$ for the weight when NGC 7250 must also be screened. The largest
$B$ is 0.1914852932, for positional covariance and curvature at 0.4 Mpc.
Only NGC 691, 2608, 3583, 5468, 5643, 7541 and 7678 can then respond.
Their maximum shift is 0.13075587 mag. To avoid a response in NGC 7250
with the same formula would require allowing an enhancement of at least
17.88% to rounding. The [75 bounds](target_bounds.csv) cover the other
choices. As a check on uniqueness, for each of the other 36 hosts the
positional order alone admits a rule and an assignment reaching the
benchmark while keeping that host screened.

Three conclusions use progressively stronger conditions.

1. With only nonnegative bounded responses, NGC 7250 must be on the
   low-field side. This alone gives no positive lower bound on its
   brightness change.
2. Suppose $A_h$ is one common nonincreasing function of the selected
   field. Write $a=A_{7250}$. At most weight $B$ can be strictly lower
   in field than NGC 7250. The remainder of the possibly responsive
   weight contributes at most $a$ per unit weight. Thus
   $C_*\le B A_{\max}+(U-B)a$. Across the 75 cases the smallest
   $(C_*-B A_{\max})/(U-B)$ lies between **0.036844 and 0.036845 mag**.
   To attain it, use the limiting curvature case with NGC 7250 at its
   upper limit, anchors high and other hosts low. Put the threshold at
   the smallest anchor upper limit. Use $A_{\max}$ below NGC 7250,
   the limiting $a$ from there up to the threshold and zero thereafter.
   The result permits discontinuous response functions. Attaining this
   scalar bound need not satisfy the paired observations.
3. If all responsive hosts share one positive step, $C_*\le U a$.
   The largest $U$ is 0.9015071552, which requires $a>0.17071034$ mag
   and $x>0.03555758$ under the same law. Equality in the optimal
   amplitude bound is reached by the [0.4 Mpc potential example](README.md#a-surviving-smaller-shift).
   With the same host state for both stellar indicators, and fixed
   colour calibration, the [normalized tip law](models.plumb.in) makes
   $T(x)-a$ more negative with increasing $x$. NGC 7250 must therefore
   have $d=\mu_{\rm Cepheid}-\mu_{\rm tip}<-0.188949$ mag relative to
   the controls. Both unchanged gravity and a uniform host calibration
   bias give zero **difference between hosts**. A calibration error
   correlated with environment could imitate the signal.

## What the development measurements say

Use the [paired observations](../stellar_reductions/pairs.csv). Subtract
the inverse-host-variance weighted mean of NGC 4424 and NGC 4639 from
NGC 7250. The weight on NGC 4424 is 0.4166155. The common zero points
cancel. The working result is **+0.014410 ± 0.161609 mag**. This is about
1.26 standard errors from the least negative binary prediction. These
are reused distances. A refitted colour relation
can also change the signal. The [stellar reconstruction](../stellar_reductions/README.md#how-much-of-a-common-shift-survives)
explains why this calculation cannot establish a detection or exclusion.
The [four-galaxy contrast](COLOUR.md) cancels any refitted common
slope, offset and zero point at fixed colour. Even the best signed
linear contrast on all ten has limited power in that experiment.

## When does the assignment cease to follow?

Vary each marginal interval about its own median $m_h$. Replace its
lower end by $m_h-\lambda(m_h-l_h)$ and its upper end by
$m_h+\lambda(u_h-m_h)$. Start at $\lambda=1$. The set of possible
responses can only grow with width. Equality still means screened.
The following are exact transition points in this particular family of
boxes, with the counterexamples appearing **strictly above** each point.

- **Calibration alone.** Until $\lambda=59195/57833=1.023550568\ldots$
  the maximum with NGC 7250 screened remains too small. The lower
  curvature limit of NGC 1015 then touches the upper limit of NGC 7250
  at 0.4 Mpc. Immediately above that width it joins the seven hosts.
  Their weight reaches 0.22653247, enough with $x=0.14917814$ to
  displayed precision. In the binary model this also shifts NGC 5643
  and fails the separate paired test.
- **Common binary step and paired cut.** Until
  $\lambda=79746/69725=1.143721764\ldots$, if NGC 7250 is screened,
  only NGC 5643 can respond among the ten pairs. The largest possible
  responding weight excluding the ten is 0.22105688 or less. That
  cannot reach $C_*$ at the cap. Even including NGC 5643 the weight
  is below 0.273029. Its common step must exceed 0.56 mag. A tip
  correction $T\le0$ then implies an absolute residual above
  $0.56-0.091=0.469$ mag in that one host. Its marginal variance is
  0.009772 mag². For positive definite $V$, Cauchy–Schwarz gives
  $r^TV^{-1}r\ge r_i^2/V_{ii}>18$ even with correlated rows. This
  argument requires the *common* step. Just beyond the second boundary
  NGC 976A can respond in the same curvature rule. The weight outside
  the ten reaches 0.23626235. All ten can remain screened.

[Three fixed constructions](examples.plumb.in) test the unmodified
primary budgets at the original expansion and supernova parameters.
The weak case uses acceleration at 50 Mpc. The other two use curvature
at 0.4 Mpc. In each case set the threshold to the NGC 7250 upper field.
The [executable](targets.py) checks host membership, weights, shifts,
accepted primary scores and the separate paired score.

| Width | Responding hosts | $x$ | Shift (mag) | Calibrator χ² / 9 | Paired χ² / 18 |
|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 0.09491083 | 0.06991568 | 8.778703 | 5.059710 |
| 1.024 | 8 | 0.14917814 | 0.15389659 | 0.030051 | 62.170656 |
| 1.144 | 9 | 0.14261640 | 0.15389659 | 0.030051 | 5.059710 |

Each primary status is accommodation. The two unchanged paired
predictions are unaffected and the middle one is contradicted.
These scopes are assessed separately. Their scores share observations.

## Reproduce

Use the same [inputs and environment](README.md#reproduction).
Run from this directory, pointing at a Plumb source checkout and an
empty output path. Raw files stay outside the repository.

~~~sh
export PP_INPUTS PLUMB_SOURCE
python -B -m unittest -v test_targets test_screening
python -B targets.py "$PP_INPUTS" "$WORK" --plumb "$PLUMB" --source "$PLUMB_SOURCE"
python -B targets.py "$PP_INPUTS" "$WORK" --plumb "$PLUMB" --source "$PLUMB_SOURCE" --replay
~~~

Python reconstructs the covariance assignment classes, solves for the
GLS weights by exact rational elimination, and forms the response sets
and outward bounds. The [Plumb module](target.plumb.in) checks 555
field decisions at the relevant boundaries, the 75 weight inequalities,
the stellar and single-host bounds, an intended conflict and an
out-of-domain refusal. The combinatorial completeness and statistical
interpretation require the arguments above. The [lock](targets.lock)
binds both generated modules and all four numerical artifacts. All
seven receipts must match their intended targets. The two compilers
used for the reproduction were the study pin and 0.4.0.
