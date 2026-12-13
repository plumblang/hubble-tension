# Can we compare the stars directly?

A proposed new test compares independent geometric distances with newly
measured Cepheid fluxes in [eleven galaxies](../pantheon_screening/GEOMETRY.md).
We tested the *design* on the coordinates and covariance of 515 stars in
the existing release. Matching period, colour and metallicity on average
is possible. The target and control **metallicity distributions cannot
match** with these stars and host shares. Even perfect geometry leaves
little statistical power for several shifts that pass the primary checks.

These are prospective calculations on previously used covariates, with
synthetic responses. We use no measured F160W magnitudes or residuals as
outcomes. We have no independent test sample here.

## What to measure

Fix the population, selection procedure and estimator before opening
outcomes. For each detected star $i$ in host $h$, form

$$
Y_i=\mu^{\rm geom}_h-m_{H,i}+R k_i+b\,p_i+\gamma z_i,
\qquad m_{H,i}=-2.5\log_{10}(F_{H,i}/F_{H,0}).
$$

$F_H$ is the calibrated intensity-mean F160W flux and $F_{H,0}$ the
corresponding reference flux. Use the same photometric system and
corrections throughout. $k$ is the F555W minus F814W colour, $p$ is
$\log_{10}(P/10\,{\rm d})$, and $z$ is the metallicity coordinate in dex.
Use geometric **luminosity** distance moduli. A positive response means
brightening at fixed distance. The signs follow the Wesenheit definition
and period–luminosity relation in [R22, Eqs. 1 and 7](https://arxiv.org/pdf/2112.04510v3).
The absolute zero point is a nuisance.

Use the [pinned R22 files](README.md#sources-and-replay) in table order. Check
the host indicators and all 2,150 SN-host periods. Keep 476 stars in nine
targets and 39 in the two controls. The period and metallicity coordinates
are the original binary32 design columns 41 and 43, counted from zero.
Check the latter against Table 2 to half a printed digit. Use the colour
in column 5 of the released `table2.tex`, in hundredths of a magnitude.
The synthetic observation covariance $V$ is the 515 by 515 principal
submatrix of the published equation covariance. It includes off-diagonals.

Let $s_i=+1$ for each target and $-1$ for each control. Choose nonnegative
$a_i$ with sum $p_h$ within each host. The nine $p_h$ are the prescribed
[geometric shares](../pantheon_screening/GEOMETRY.md), normalized with
the sum of the nine rounded integer numerators, 901507155160. Each control
has share $1/2$. The statistic $L=\sum_i s_i a_iY_i$ cancels a common
intercept. Impose three more equalities,

$$
\sum_i s_i a_i(p_i,k_i,z_i)=0.
$$

These remove arbitrary errors in the three **common linear slopes** at
the chosen coordinates. The [signed calibration analysis](README.md#a-positive-prediction-through-the-signed-fit)
allows fresh positive host averages. Nonnegative weights within a host
preserve its slope envelope under the stated fixed-selection assumptions.
Transferring the old calibration to the new sample still needs those
physical premises.

## Precision cost

Use $Q=\operatorname{diag}(s)V\operatorname{diag}(s)$. The table summarizes
the feasible solutions. Reproduction writes the weight numerators to
`data/stars.csv`. The [module](balance.plumb.in) states their denominators.
Each SD is the minimum $\sqrt{a^TQa}$ in its class to the displayed
precision, assuming perfect geometric distances.

| Constraints in addition to host shares | Positive weights | SD in mag | Metallicity distance in dex |
|---|---:|---:|---:|
| None | 325 | 0.08447268 | 0.10157085 |
| Three matched means | 189 | 0.10181620 | 0.04042599 |
| Three means and minimum metallicity distance | 113 | 0.15009851 | 0.01508230 |

See [per-host counts and effective sample sizes](balance.csv). A
basic linear-programming solution can attain the same minimum distance
using only 19 stars. Optimizing variance over *all* minimizers gives the
last row. Every minimizer puts the full NGC 7250 share on the same one
star, zero-based R22 row 2001. Requiring positive weight on every star
would exclude all such minimizers.

### A sharp support bound

Write $F$ for the target minus control cumulative distribution function
of $z$ under these weights. The one-dimensional Wasserstein distance
$W_1=\int |F(t)|\,dt$ bounds the contrast of any common $K$-Lipschitz
metallicity error by $K W_1$. This follows by integrating the finite
sum by parts. A piecewise linear function with slope $-K\,\mathrm{sign}(F)$
attains the bound.

The lowest metallicity among controls is
$m=-1957213056/2^{33}$, in NGC 4639. All 21 NGC 7250 stars have
$z\le e=-2265677568/2^{33}<m$. The absolute deviation $|z-m|$ has
Lipschitz constant one. Equal total masses and equal means give

$$
 W_1\ge\sum_i s_i a_i |z_i-m|
 =2\sum_{s_i=1}a_i(m-z_i)_+
 \ \ge\ 2p_{\rm N7250}(m-e)=0.01508230494\ldots\ {\rm dex}.
$$

Equality requires the NGC 7250 stars carrying weight to have $z=e$,
all other weighted targets to have $z\ge m$, and $F(t)\le0$ above $m$.
The latter condition is checked just before each higher control atom
because only adding control mass can decrease $F$. Targets above the
largest control are allowed. The third solution in the table attains
the bound exactly.

### Certifying the variance minima

Let $Aa\ge b$ consist of the host and moment equalities that apply, and
any necessary cumulative inequalities in the form $-F(t^-)\ge0$. Use
unrestricted multipliers on equalities and nonnegative ones on
inequalities. For any proposed vector $a_0$ and admissible multipliers
$\lambda$, put $r=Qa_0-A^T\lambda$. Positive definiteness gives

$$
 a^TQa\ \ge\
 2\left(b^T\lambda+\sum_h p_h \min_{i\in h}r_i\right)-a_0^TQa_0.
$$

Take each minimum over *all* allowed stars in that host, including those
with zero trial weight. Only the third calculation excludes stars forced
to zero by the support bound. Here a subset of the cumulative constraints
already suffices for the lower bound. Check the full integral on the
upper witness.

[The verifier](balance.py) proposes weights using a floating-point
linear solve. It rounds to a grid, repairs the exact equalities with
rational elimination and checks positivity, group sums and all required
moments. Variances and tangent bounds use integer products of the exact
binary32 covariance scaled by $2^{50}$. Each pair of bounds differs by
less than $10^{-9}$ mag². The rounded dual multipliers and pivot rows
are reusable witnesses. Neither optimizer convergence nor a solver's
choice of optimal support is required for the inequality.

## Where the prediction fails

**Additional curvature.** Consider the [admissible all-target example](README.md#which-biases-make-an-independent-test-impossible)
at a 0.0146 mag correction under an alternative row assignment. It
predicts a contrast at most $0.0146(4.11)/4.61591115<0.013$ mag.
Retain 0.003 mag of bounded bias per host for other errors. Between two
explanations this can already cover 0.012 mag. If each explanation
can also have a different residual function of metallicity with slope
bounded by 0.034 mag per dex, opposite signed multiples of $|z-m|$
add at least $2(0.034)(0.01508230)$ mag of available range. The sum
exceeds the signal. **For every fixed choice of mean-balanced weights,
the two models can agree on this scalar even with zero measurement
noise.** The nuisance choices may depend on the weights. This argument
does not match the entire stellar vector. It would also fail if one
fixed error curve were required to be identical in both explanations.
Do not count metallicity twice if it was included in the original bias
allowance. The extra slope bound is a stress value with no empirical
calibration here.

**Discontinuities.** A step on $z<-0.25$ loads the statistic by at
least the NGC 7250 share, 0.21000149, times its amplitude. A small
$W_1$ alone cannot bound the effect of an arbitrary step.

**Coordinates and selection.** A half-digit colour uncertainty on
each side of the contrast can leave 0.01 mag of true colour mismatch
despite exact balance on printed values. At $R=0.386$ that alone could
give 0.00386 mag in a worst-case rounding calculation. Individual colour
measurement errors can also share noise with the photometry. A
flux-dependent cut can reverse even the sign. Two stars at magnitudes
$-0.20,+0.02$ relative to a cutoff of zero brighten by 0.03 mag apiece.
The selected mean moves from $-0.20$ to $-0.12$, **fainter** by 0.08 mag.
Actual completeness, crowding, dust, period selection and distance errors
need explicit validation. See [R22 §6.1](https://arxiv.org/pdf/2112.04510v3)
for its treatment of selection and outliers.

## Could any test do better on all 515 stars?

Consider the [positional common step](../pantheon_screening/GEOMETRY.md)
on the 32 eligible hosts of the 0.4 Mpc potential rule, with identical
old and new host responses. It gives the same shift $A=C/U$ on all nine
targets and none on the two controls, where the original responding
weight $U=0.901507155155\ldots$ is used before rounding.

Assume one fresh Gaussian vector with exactly the design and covariance
above, perfect independent geometry, fixed membership, no other bias and
an unrestricted common intercept and three slopes. Let $u$ indicate the
targets and $X$ contain the four nuisance columns. Plumb verifies

$$
 176.195580 < I=\min_b (u-Xb)^T V^{-1}(u-Xb) < 176.195581
 \quad({\rm mag}^{-2}).
$$

The native score uses a synthetic 1 mag shift. Its comparison budget
of 177 is a regression check only. Projecting onto the complement of the
whitened nuisance space leaves distance $A\sqrt I$. A null mean can
match the discarded projection exactly. The Gaussian likelihood ratio
for that pair bounds the power of *every* test of size at most 0.005
uniformly over nuisance values. The one-sided projected score attains
$\Phi(A\sqrt I-\Phi^{-1}(0.995))$ for this specified direction.

The [signed stellar fit](layers.py) also checks a more adverse example.
Give the old 32 responding hosts a common force amplitude $g$. For
each old star choose slope 5.17 on positive calibration influence
and 4.11 on negative influence. Then $C/g$ is in $(4.74158880,4.74158881)$
in published order and $(4.61591115,4.61591116)$ for q00. Choose slope
4.11 throughout the fresh sample. This leaves an equal shift
$A=4.11g$ on the nine targets. These endpoints are allowed by the
broad independent slope envelope. They do not model an observed crossing
distribution. When $B>0$, choose opposite endpoint biases of magnitude
$B$ in the two explanations, each directed to shrink the difference
between groups. With a free intercept the remaining step is $A-4B$.

| Calibration $C$ in mag | Old and fresh slopes | Assignment | $B$ in mag | Outward power ceiling |
|---|---|---|---:|---:|
| [0.048](../pantheon_screening/QUARTET.md) | Same constant | Published | 0 | 3.0807% |
| [0.1538965945](../stellar_calibration/README.md) | Same constant | Published | 0 | 37.8341% |
| 0.048 | Separate | Published | 0 | 2.1509% |
| 0.1538965945 | Separate | Published | 0 | 21.0373% |
| [0.0146](../pantheon_screening/ATTACHMENT.md) | Separate | Continuous family minimum, q00 weights | 0 | 0.8125% |
| 0.0146 | Separate | Continuous family minimum, q00 weights | 0.003 | 0.5196% |

The last point satisfies all eight numerical limits under a hypothetical
assignment. The automatic baseline verdict remains unresolved. It is
a sensitivity calculation. A test that must remain valid in this
larger family cannot guarantee substantially more than its 0.5%
false-alarm probability in this particular design.

These bounds apply even if the full vector is available and the direction
is specified in advance. A common shift at the lower point is enough
to defeat a 90% guarantee over a larger alternative class containing it.
The calculation conditions on a hypothetical repeat of the old covariance.
New photometry, different covariance or calibrated external slope
constraints change the experiment.

## Adding additional control populations

[The screened-anchor calculation](ANCHORS.md) admits HST observations in
NGC 4258 and the Large Magellanic Cloud. It separately minimizes the
integrated metallicity gap and the largest gap across a single threshold.

## Reproduce

Use the [R22 input and compiler instructions](README.md#sources-and-replay).
From this directory with a fresh working folder, run

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
work=$(mktemp -d)
python -B -m unittest -v test_balance
python -B balance.py "$R22_INPUTS" "$work/study" --source "$PLUMB_SOURCE"
python -B balance.py "$R22_INPUTS" "$work/study" --source "$PLUMB_SOURCE" --replay
~~~

The [locked Plumb module](balance.plumb.in) checks all three sets of host
sums and signs, both matched moment vectors, the coordinate gap, the
sensitivity inequality, a selection reversal, an empty-selection refusal
and the projected information. Python verifies the conversion, exact
variance bounds, full $W_1$ integral and outward Gaussian power bounds.
The [tests](test_balance.py) include a separate transport LP, SVD solves
on each active face, QR projection, changed weights and rejection cases.
The study compiler and Plumb 0.4.0 reproduced the same receipt body and
all 12 expectations under two numerical stacks.
