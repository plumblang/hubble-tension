# Can background errors imitate a stellar force?

A host distance absorbs an additive offset common to all its Cepheids.
An error proportional to each star's local background also changes the
pattern **within** the host. The released covariance gives a way to
calculate how much leverage that pattern offers.

At the [central example](../central/README.md), both explanations move
the assumed Pantheon+ calibration by **48 millimagnitudes** (mmag).
Use the entire non-supernova R22 fit. A new Gaussian draw with its
covariance could distinguish the fixed force from *any* combination
of the 38 local background patterns with **96.60% power** at one-sided
size 0.005. If the calibration can also move entire hosts, the guaranteed
power depends on how much of the 48 mmag is invisible to the residuals.

| Stellar responses allowed | 90% power possible through this hidden contribution | 90% impossible by this contribution |
|---|---:|---:|
| Central assignment, fixed mass and crossing | 5.887 mmag | 5.888 mmag |
| Free gain per host, measured periods and arbitrary mixtures of the two crossing tracks | 1.371 mmag | 1.377 mmag |
| Free gain per host, any coefficient in the full grid range at any period | No guarantee | 0 mmag |

These budgets apply to the **weighted change of the old calibration**.
They are different from the per-host errors in the [eleven-galaxy
comparison](../panel/README.md). The two experiments have different
data, nuisance spaces and noise. The repeat here includes the original
ancillary equations. The released rows are development data. No new
outcome was used. Neither a Gaussian repeat at this precision nor a
bound on the hidden calibration has been established.

## Which background pattern?

Use the [R22 machine release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)
at `c447f0fe`. [R22 §3.3 and Eq. 8](https://arxiv.org/pdf/2112.04510v3#page=20)
describe injections near the measured positions and a local covariance
term based on 20% of the background correction. [Eq. 9](https://arxiv.org/pdf/2112.04510v3#page=21)
adds a shared abundance term. For rows 0–2592, the 37 supernova hosts
and NGC 4258, let $m_{ij}$ be the binary64 abundance product from
[the cross-host reconstruction](../CALIBRATION.md), before the last cast.
Writing $F$ for rounding to binary32, a compatible encoding is

$$
u_i=F(F(k_i/1000)\,F(0.2)),\qquad
V_{ij}=F(m_{ij}+F(u_i u_j))\quad (i\ne j,\ h_i=h_j).
$$

[The decoder](../crowding_rows.py) subtracts $m$ and uses a triangle
of large off-diagonal entries to propose one loading. The product with
that row gives every other loading in the host. Choose the sign so the
largest absolute coefficient is positive, breaking ties by release order.
Each whole column can be negated without changing any inference below.

The integer hypothesis permits $0<|k_i|\le10^4$ mmag. For each pivot
edge set $x=5000^2 |V_{ij}-m_{ij}|$ and
$e=(2x+5000^2 |m_{ij}|)10^{-6}$. Then $|k_i k_j|$ lies between $x-e$
and $x+e$. The nonzero products are normal at binary32 precision. The
product before addition has at most seven binary32 rounding factors
(two casts and one multiplication for each loading, then one product).
The final addition and cast contribute at most $10^{-7}$ times the sum
of absolute magnitudes. Applying the triangle inequality and solving for
the unknown product gives the outward bound above. The check uses exact
rational arithmetic on the stored entries and the specified binary64
abundance product. Two incident edges divided by the third place $k_i^2$
strictly between the adjacent half-integer squares. Reconstructing every
cell confirms relative signs and rounding.

* All **228,209** within-host pairs and **3,132,319** cross-host pairs
  reproduce the stored entries exactly. The remaining diagonal variances
  are positive. The fit uses the original covariance including its diagonal.
* The 2,593 signed keys span −32 to 1,497 mmag. Three are negative under
  this orientation. NGC 3583 ID 116711 has key 1,316. It already occurs in
  the fit. The key describes a covariance loading. Detection requires separate evidence.
* A covariance factorization cannot identify the physical cause, recover
  injection trials or establish the sign of a calibration error. R22
  [Appendix B.3](https://arxiv.org/pdf/2112.04510v3#page=61) examines a
  pooled trend with background. Here the coefficient may differ in each
  galaxy. A coherent host offset has no within-host trend.

## What the existing observations say

Use zero-based R22 rows 0–3129 and 3207–3214, with the supernova
intercept column 42 removed. $X$ contains the 45 retained columns,
$V$ the corresponding principal covariance in mag², $y$ the adjusted
right-hand side. A brightening correction $s$ enters as $y+s$.
Let $U_{ih}=k_i/1024$ on rows from host $h$ and zero elsewhere.
The dyadic rescaling preserves the exact column space and makes every
entry exactly representable. A coefficient $\theta_h$ in mag corresponds
to $(1000/1024)\theta_h$ mag per mag of inferred background. Coefficients
are unrestricted. They describe hypothetical changes in the mean.
We keep $V$ fixed, including the original statistical scatter. We add no
second variance term or penalty for the same background pattern.

| Fitted correction | Minimum residual χ² |
|---|---:|
| Original fit or the constant offset in the 28 responding hosts | 3243.6553 |
| Fixed force | 3242.4330 |
| Local backgrounds with 38 free coefficients | 3216.1852 |
| Same 38 coefficients required to move the calibration by +48 mmag | 3243.6629 |

The fitted correction projected onto the calibration is **−8.668 mmag**
with a model standard deviation of **10.811 mmag**. Requiring +48 adds
27.478 to the score relative to the free background fit. Compared with
the original fit, the change is only +0.008. The two comparisons answer
different questions. The free fit also uses 38 more parameters. This
retrospective profile supplies no discovery significance, evidence ratio
or second independent likelihood. The [original field step](../central/law.plumb)
remains invisible to these residuals because the 37 host indicators are
columns of $X$.

## A calibration measurement from the residuals

Use the 77 original positional Pantheon+ calibrator equations and the
[host map](../../pantheon_screening/hosts.csv). The [weight calculation](../m31.py)
solves the symmetrized binary64 block exactly, then pools by host. Extend
the 37 weights $w$ by eight zeros. Define

$$
 K=(X^\top V^{-1}X)^{-1}X^\top V^{-1},\qquad
 t=K^\top w,\qquad a=U^\top t,\qquad A=[X\ U].
$$

The assumed transfer is $t^\top s$. This is the same [distance-response
assumption](../transfer/README.md) as in the central example. An alternative
estimator, different covariance order or reselected sample needs its own
calculation. There is no Pantheon+ magnitude score in this experiment.

Choose $z$ to minimize $z^\top Vz$ subject to $X^\top z=0$ and
$U^\top z=a$. The statistic $-z^\top y$ removes the fitted ladder
coefficients and measures exactly the transferred part of any background
correction $U\theta$. Its variance is $\sigma^2=z^\top Vz$. Under a force
$s$ the expectation is $z^\top s$, only **+0.454 mmag** at the reference
assignment. Under a calibration correction with hidden contribution $b$
it is $C-b$, where $C=0.048$ mag. The hidden term may be any supernova-host
step in the fitted column space with $|b|\le B$.

Let $R$ whiten by $V$ and project off the whitened columns of $A$.
For the observed fit and for the fixed-signal separation respectively,

$$
 Q(C)=\|Ry\|^2+(C+z^\top y)^2/\sigma^2,\qquad
 D^2(s,B)=\|Rs\|^2+
 \frac{\max(0,|C-z^\top s|-B)^2}{\sigma^2}.
$$

The first term is orthogonal to the full fitted space. The least costly
change in the remaining scalar is along the whitened $Vz$ direction,
which lies in that space. This proves both formulas and attains the
minima. For a fixed force the rival means form a convex set. Projection
onto the line joining the force to its nearest rival is a size-0.005
test against the whole family. The nearest pair gives the matching
Neyman–Pearson upper bound. Power is $\Phi(D-z_{0.995})$.
If the entire 48 mmag can come from a host step, even the single pure
step against the force has squared separation 0.03408224 or less and
power below **0.840%**. Allowing additional local terms can reduce it
further.

## How much depends on the stellar population?

The fixed assignment uses the [same central field, mass proxy and
second crossing](../INJECTION.md). The recorded step coefficient falls
short of the scalar target by $1.82\times10^{-13}$ mag. Preserve its
digits for the historical comparison. For the design boundary multiply
each supplied signal by $C/(t^\top s)$ to put it exactly on target.

Now let $s_i=g_h\kappa_i$ in each supernova host and zero on the anchors.
Allow **any** independent host gains from zero to
$G=2.5\log_{10}(1.15)$ mag. Require $t^\top s=C$.
At each measured period let $\kappa_i$ lie between the two interpolated
crossing values, using the [mass proxy](https://arxiv.org/pdf/2512.14814v1#page=6)
and [Table II](https://arxiv.org/pdf/1907.03775v3#page=8) with 0.65 added.
This allows fractional mixtures in the mean. It relaxes a common screening
law. A guarantee for this larger set also covers any contained field
assignment. A difficult pair in the larger set need not occur in a
particular field model or stellar catalogue.

**A test for all mixtures.** The [search](../crowding_search.py) proposes
a difficult vector $s_0$ by minimizing the separation at the power
boundary. At a trial linear objective, price the equality $t^\top s=C$,
choose the more adverse endpoint for each star, and turn on the hosts with
positive total contribution. Interpolate between the two choices bracketing
the target. A line search toward this plan improves the example. None
of the guarantees requires convergence.

For the unnormalized track witness, solve
$V\ell=A h-(2956/2^{20})s_0$ with the same linear constraints as $z$.
This perturbs the score along a residual direction while preserving
its response to **every** background coefficient. For $p=0.068438$,
$v=\ell-pt$ and endpoint slopes $l_i,u_i$,

$$
 \ell^\top s\le p C + G
 \sum_h \max\left(0,\sum_{i\in h}\max(v_i l_i,v_i u_i)\right).
$$

The inner maximum chooses a crossing separately for each star. The
outer maximum applies a single gain to the whole host. Six hosts contribute positively. The
upper bound is **4.684463 mmag**. The standard deviation of the test
is below **10.873748 mmag**. Reject calibration for sufficiently small
$-\ell^\top y$. At $B=1.371$ mmag, the worst mean gap still exceeds
$(z_{0.995}+z_{0.90})$ times this noise.

**An upper limit for every test.** [The witnesses](witnesses.csv)
contain a gain and shift in units of $2^{-44}$ mag per row on each
of two designs. The first uses the track intervals. Its $z$ projection
is 5.16591 mmag. After normalization, $\|Rs\|^2<0.172543$. At $B=1.377$
mmag this pair has $D<z_{0.995}+z_{0.90}$. The second allows each
coefficient to be anywhere in [4.11, 5.17] independently of period.
Its projection is 7.50418 mmag and $\|Rs\|^2<0.278295$. Even at $B=0$
its pair limits power to **88.64%** or less. This last example tests
loss of the mass and crossing information. Neither example is asserted
to fit all other observational constraints.

## Verification and replay

[Plumb](residuals.plumb.in) fits the 45- and 83-column designs by
validated GLS. [The design checks](diagnostic.plumb.in) enclose the
two track interpolations, verify witness membership, check the four
parts of the 37-host bound and test both sides of the power boundary.
An asserted guarantee for the wide population conflicts. Standardizing
at zero noise is refused. The Plumb receipts and the [outer checks](../crowding_check.py)
are needed together. The latter bind the source rows, verify constant
gains within hosts, and check every fitted coefficient and residual
against an independent whitened QR solve. The normal quantiles use
rational integration.

[The linear certificates](../crowding_dual.py) check the two constrained
weight systems and the tilted one with integer residuals. For
$Vq=Mh+r,\ M^\top q=c$, denote the stationarity and constraint defects
of a proposed solution by $e$ and $f$. A square row minor of $M$ gives
a left inverse with infinity norm at most 2048 by an integer Neumann
check. Its transpose corrects the constraint with 1-norm at most
$2048\|f\|_1$. Since every marginal standard deviation is at most 10,
this costs at most $20480\|f\|_1$ in the $V$ norm. In the null space,
orthogonal projection costs at most $\|V^{-1/2}e\|_2$.
The Plumb lower bound $10^{-9}$ on the diagonally scaled covariance
and the verified dyadic scales give $\|V^{-1/2}\|_2\le2\,10^9$.
Include the propagated uncertainty of $U^\top t$ in the constraint defect.
Each printed weight vector has total absolute error below $10^{-13}$,
including rounding. The support bound allows another unit in the last
place on each slope, stored in units of $10^{-10}$.

Use Plumb `aaef3077` and its standard library. Obtain the five R22
and two Pantheon+ files as in [the parent replay](../README.md#sources-and-replay).
Run from the parent directory with Python 3.11+, NumPy, SciPy and Astropy.

```sh
export PLUMB_BIN PLUMB_SOURCE R22_INPUTS PP_INPUTS
export PLUMB_OFFLINE=1 PLUMB_STD_DATA_DIR="$PLUMB_SOURCE/std"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python -B -m unittest -v test_crowding
work=$(mktemp -d)
python -B crowding_check.py "$R22_INPUTS" "$PP_INPUTS" "$work/test" \
  --plumb "$PLUMB_BIN" --std "$PLUMB_SOURCE/std"
python -B crowding_check.py "$R22_INPUTS" "$PP_INPUTS" "$work/test" \
  --plumb "$PLUMB_BIN" --std "$PLUMB_SOURCE/std" --replay
```

The [reviewed lock](reviewed.lock) pins the five modules and eleven
artifacts. The output includes the runnable source, two receipt directories,
a fixed-assignment power curve and the 38 coefficients of each constrained
fit. In the coefficients file, loading is $a_h$ and the four fitted columns
are $\theta_h$ in mag. To search again run
`python -B crowding_search.py "$R22_INPUTS" "$PP_INPUTS" "$work/trial.csv"`.
Floating-point proposals can vary. The replay checks the frozen witnesses.

Changing the retained rows, refitting the photometry, revising the noise
model, varying anchor physics or choosing the experiment after looking
at a new outcome can change these results. The historical data cannot
establish independence for a future test.
