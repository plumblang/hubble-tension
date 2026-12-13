# Host covariance structure and the distance response

**The available covariance can permit the reversal, but the unknown
distance errors matter.** Allocating every cross-host `STATONLY` entry
to the shared distance reduction still permits scores of **9.00338** and
**7.88493** at the original fixed background. The required distance
variances can be quite large. Under a different assumption that the
reported R22 errors also apply to the Pantheon+ distances at printed
precision, even the most adverse linear response clears the limit.

## One covariance with two responses

Use the [central injection](../INJECTION.md), [crosswalk](../CROSSWALK.md)
and [operator notation](README.md). In the positional statistical matrix
$B$, all curve pairs for each of the 666 distinct host pairs have identical
entries at the file precision. Let $A$ be the 77 by 37 incidence matrix.
For hosts $h\ne j$ set $C_{hj}=B_{ab}$ for any curves $a\in h,b\in j$.
Set the distance variances to
$C_{hh}=0.906/(\mathbf 1^T B_{hh}^{-1}\mathbf 1)$, where $B_{hh}$ is
the host's curve block. Then $B_{cc}-ACA^T$ is block diagonal by host.

The 37 by 37 increment $S=C-Q_0Q_0^T$ is positive definite.
Choose the response to the whitened injection residual $r$ using

$$
 t=0.999\,Sw/\sqrt{w^TSw},\qquad
 Q_\pm=Q_0\pm t\hat r^T+LR^T,\qquad
 LL^T=S-tt^T.
$$

The 37 columns of $R$ are orthonormal and perpendicular to the design,
$e$ and $r$. Thus $R^Ts=0$. Both maps satisfy $Q_\pm X=H$, $Q_\pm z=d$
and $Q_\pm Q_\pm^T=C$. Their injected host shifts differ by $2\|r\|t$.
[The calculation](structure.py) uses a fixed seed to choose the orthogonal
completion and factors both full 1,701 by 1,701 remainders for each map.

| Quantity | Value |
| --- | ---: |
| Smallest eigenvalue of $S$ | 0.0031716683 mag² |
| Smallest `STATONLY` Schur remainder eigenvalue | 0.0003715919 mag² |
| Smallest `STAT+SYS` Schur remainder eigenvalue | 0.0000304711 mag² |
| Lower correction and score | 0.04510171459 mag and 9.00338246 |
| Upper correction and score | 0.05089863426 mag and 7.88492806 |

We chose 0.906 and 0.999 **after seeing the outcomes and the limit**.
These choices establish existence within a conditional class. They
are unsuitable for a prospective estimator. The host variances here
range from 1.17 to 22.84 times those of the direct R22 fit, with the
largest ratio at N1365. If $C_{hh}\le k(PP^T)_{hh}$, the bound
$|w^T(Q-Q_0)s|\le\|r\|\sqrt{w^TSw}$ with those fixed off-diagonal entries
requires **$k>2.38652827$** for a reversal at the stated background.

## How small would the errors need to be?

Return to the [two full covariance envelopes](README.md) with free
cross-host entries. Suppose an external source gives an upper bound
$v_i$ on each of the 37 distance variances. Write $a=(Q_0-Q)\hat r$.
The variance cap gives $|a_i|\le\sqrt{v_i-(Q_0Q_0^T)_{ii}}$. The converse
holds inside both covariance ellipsoids by taking $Q=Q_0-a\hat r^T$.
Thus the minimum correction is the centre minus $\|r\|$ times the largest
$w^Ta$ in the intersection of those ellipsoids and the coordinate box.

The [error-cap test](test_structure.py) checks the active constraints,
multipliers, complementarity and attainment. With positive weights, if
the positive box corner fits in the ellipsoids it maximizes the objective.
Otherwise the same slice argument as in the [operator study](README.md)
applies with upper bounds on $a$. The stated solutions also satisfy the
second full covariance envelope.

* Taking each upper SD to be its R22 Table 6 number plus 0.0005 mag,
  the upper end of its printed cell, gives a minimum correction of
  **0.04658125982 mag** and a worst score of **8.71087**.
* With a common allowance above the printed SD, the minimum touches the
  fixed-background boundary between **0.00202138 and 0.00202139 mag**.
* Capping each variance at a common multiple of its direct R22 value
  puts this transition between **1.06585844 and 1.06585845**.

These numerical thresholds concern *distance-only* errors in the same
linear design. The [R22 reproduction](../CROSSWALK.md) checks those
printed errors against R22. A keyed Pantheon+ covariance split is still
needed to apply them to the production reduction.

## Axis and supernova controls

The [alternative covariance order](../../pantheon_axes/README.md)
remains a hypothesis. Rekeying both matrices gives an intercept of
−19.25366656 mag, variance 0.00088519525365 mag² and a central response
of 0.0462340181 mag. At $M_B=-19.3843203$ mag, crossing the limit needs
a downward change of 0.00483697 mag. Full `STATONLY` permits at most
0.00317073 mag, giving a score at most 8.66712. The other seven scores
must be evaluated separately under the reprojected reduction.

Assuming independent statistical errors for distinct supernovae after
subtracting a common host variance fails in N3147 under both orders.
Each pair of its three events has covariance 0.05463299 mag². The
diagonal for 1997bq is just 0.05283378 mag². Assigning the whole common
term to distance leaves a negative variance of −0.00179921 mag².
This rules out that specific independence assumption.

## The proposed Gaia variance edit

Changing the [one Milky Way prior](../distance_origin/README.md) from
roughly 0.025 to 0.023 mag nearly reproduces the candidate cross-host
covariance. The positional correction changes from 0.04800000 to
0.04800104 mag, giving a score of 8.43472. The edited host means move
in the wrong direction. The prior edit changes the input covariance
itself. In the unchanged design and noise model any unbiased operator
obeys $QQ^T-PP^T\succeq 0$, whereas the prior edit reduces the covariance.

## Replay

From this directory with the [existing inputs](../CROSSWALK.md#replay),
run the numerical checks below. They use floating-point matrix
factorizations. No new or held-out observations enter the calculation.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B structure.py "$R22_INPUTS" "$PP_INPUTS"
python -B -m unittest -v test_structure test_operators
ruff format --check .
ruff check .
~~~
