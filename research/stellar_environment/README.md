# Can we distinguish a force from a uniform calibration shift by where the stars live?

A change in gravity confined to low-field galaxies should leave some Cepheids
unchanged. We can use them to calibrate the same supernovae again. Under
the assumptions below, the difference between the two calibrations recovers
the **entire** effect of the force on the fitted supernova magnitude. A
uniform offset of all host Cepheids gives zero difference.

In the published development sample, two hosts qualify as controls across
all 15 field choices. They give **+0.1273 ± 0.1263 mag**. Both zero and the
[benchmark](../stellar_calibration/README.md) of +0.15390 mag are plausible.
Using all 15 controls separately improves sensitivity. Even so, under a fixed
Gaussian design with a 0.5% false-alarm limit, the best worst-case power
against a shift of that size lies between **50.1065% and 51.0800%**. The bounds
concern a specified family of mean shifts. The galaxies were already studied.
These are retrospective diagnostics and design calculations.

## Which rows can act as controls?

For one of the three proxy fields and five radii in
[Högås et al., Eq. 9 and Table I](https://arxiv.org/pdf/2512.14814v1),
write $p$ for the log field and $p_*$ for a common threshold. A response
requires $p<p_*$. Assume that the Milky Way, LMC and NGC 4258 are screened.
This restriction is narrower than the paper's analysis, which allows anchor
Cepheids to respond. Let $l_h$ and $u_a$ denote a host's lower and an anchor's
upper quoted 68% limits. Then

$$
 l_h \ge \min_a u_a \quad\Longrightarrow\quad
 p_h\ge l_h \ge \min_a u_a\ge\min_a p_a\ge p_* .
$$

Treat the marginal intervals as a conditional box. Their joint coverage
is unknown. No distribution or independence across fields is assumed.
[The field calculation](field.plumb.in) checks all 555 decisions on the
[released metadata](https://github.com/marcushogas/Distance-Ladder-Fifth-Force/blob/1028917584506d4c66692ef31cc0e664841c39b3/data/Table_I.txt).
The 15 sets of controls contain 5 to 22 of 37 hosts. Their intersection
is NGC 4424 and NGC 4639, with nine and thirty Cepheids respectively.
The complement is eligible to respond. A given threshold may leave more
hosts screened.

Use the [R22](https://arxiv.org/pdf/2112.04510v3) calibration equations
and [Table 2](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/table2.tex).
Verify every host name against the 37 released indicator columns and
every period against the log-period column at printed precision. The
full fit retains 3,215 equations and 46 coefficients. Each control
[fit](fit.plumb.in) keeps the Cepheids of the forced controls and **all**
1,065 equations following the 2,150 host rows, including all 77 calibrator
light curves. Keep all columns and the principal covariance. No Hubble-flow
rows enter. The original 3,400 score cut is a computational control only.
The different subsets have different dimensions and their scores are never
subtracted or combined.

## Why differencing the fits works

Write $y=Xq-s+\epsilon$, where positive $s$ denotes brighter stars in
magnitudes, $\epsilon$ has mean zero and covariance $V$, and $q$ includes
host distances and $M_B$. For the full and control-only generalized
least-squares (GLS) fits, let $w$ and $w_k$ be the row weights returning
$M_B$. Pad the control weights with zeros on omitted rows. With $e$ the
$M_B$ coordinate, $w^TX=w_k^TX=e^T$. Put

$$
 C=-w^Ts,\qquad d_k=(w-w_k)^Ty.
$$

If $k$ is the true field choice, $w_k^Ts=0$ and $E[d_k]=C$. This holds
even if every affected star has its own response. For a uniform offset,
the [host indicator is in the design span](../cepheid_response/README.md#what-survives-calibration).
It shifts both fitted magnitudes equally, so $E[d_k]=0$ for every $k$.
An environment-dependent calibration error with the same $s$ would exactly
mimic the force. We have no way to separate those two with this statistic.

The fits overlap. Since $Vw=X(X^TV^{-1}X)^{-1}e$, one has
$w_k^TVw=w^TVw$. Consequently

$$
 \sigma_k^2=(w-w_k)^TV(w-w_k)
 =\operatorname{Var}(\widehat M_{B,k})-\operatorname{Var}(\widehat M_B).
$$

[All 16 differences](contrasts.csv) use this identity, independently checked
by applying both weights to the original covariance. Correlations among
the 15 field contrasts range from −0.161 to +0.911. For an unknown true
choice, the maximum of the 15 one-sided upper endpoints
$d_k+1.644854\sigma_k$ covers its shift with at least 95% probability in
the stipulated fixed Gaussian experiment. The maximum includes the true
choice's endpoint regardless of correlation. It is 0.15991 mag for the
0.4 Mpc potential mask. This retains the benchmark. Selecting the most
restrictive endpoint would invalidate the coverage argument.

## How much information is available?

Consider repetitions of this same fixed design with known Gaussian
covariance and unrestricted $q$. The null is zero or a uniform host
shift. An alternative must have $-w^Ts=C>0$ and vanish on the retained
rows for at least one of the 15 masks. The size limit is 0.005 under
every null. The question is the supremum over tests of their least power
across this class, conditional on $C$. The following lower and upper
bounds apply to that same question.

1. **Achievable.** Ten control sets contain a smaller one from this list.
   If a shift vanishes on the true controls, it also vanishes on one of
   five sets. Keep potential at 0.4, 18.1 and 50 Mpc, and acceleration at
   1.4 and 50 Mpc. Reject if any of their $d_k/\sigma_k>C/\sigma_k-g$.
   Choose $g$ so $\sum_k\Phi(g-C/\sigma_k)=0.005$. The union bound controls
   size under both nulls. At least one coordinate really has mean $C$ in
   magnitude units, so power is at least $\Phi(g)$. Other coordinates can
   have arbitrary means. Using only the two common hosts would give 8.74%
   power at $C=11.25\log_{10}(1.032)$ mag.
2. **Ceiling.** Use the 0.4 Mpc potential mask. Define
   $h_k=(X_k^TV_k^{-1}X_k)^{-1}e$ on the retained rows and set
   $s_*=(C/\sigma_k^2)(Vw_k-Xh_k)$. The retained entries vanish by the
   GLS equations, and $-w^Ts_*=C$ by the covariance identity. After
   projection off the design the residual is
   $(C/\sigma_k^2)V(w_k-w)$, of whitened length $D=C/\sigma_k$.
   This alternative attains the smallest possible distance for this mask.
   Indeed the contrast has unit response to $C$, so Cauchy–Schwarz
   requires $D\ge C/\sigma_k$ for every admissible response there.
   The closest null can absorb the design component. The most powerful test
   of these two simple Gaussian means gives power $\Phi(D-\Phi^{-1}(0.995))$.
   Any test valid under every null must obey the same ceiling here.

[The operating calculation](sensitivity.py) gives numerical bounds 0.501067
and 0.510795 at 0.15389659 mag. At an illustrative 0.04511843 mag they
become 0.021889 and 0.034937. This second amplitude shows sensitivity to
the target. Neither value is a refit of the primary campaign with new
field assignments. For 200,000 common Gaussian draws with seed 2601213,
the first test gave 0.00493 false alarms and 0.50349 power at the aligned
alternative. The simulation checks implementation. The analytic inequality
controls size. A stricter discovery criterion can only reduce the attainable
power if it enlarges the null or adds a reporting requirement.

**Physical interpretation.** Put all three anchors at their upper limits,
$p_*=-8.05972$ and the hosts at their lower limits for the 0.4 Mpc
potential. This corner has no assigned probability. It keeps five hosts
screened. The aligned construction brightens the other 1,982 Cepheids
by 0.15600 to 0.18618 mag in the numerical fit. It is an adversarial
response, without an associated stellar law. Requiring a constant shift
on these 32 hosts instead gives effective weight 0.88170611, hence a step
$C/0.88170611$ or $x=0.03637047$ in the constant-response law. The
corresponding distance 2.61879948 gives a slightly weaker upper bound
of 51.72%. This step alone would not justify an upper bound of 51.08%.

A zero-shift null can increase $M_B$ by $C$ when matching the nuisance
component. A matched uniform calibration error can keep the same $M_B$
by moving other nuisance coordinates. Neither fit contains $H_0$. Holding
all other coefficients fixed changes the experiment. A uniform M31 change
can be absorbed in its free distance column. A period-dependent change
generally cannot. The LMC and SMC share the printed field range.

The calculation holds periods, metallicity corrections, crowding, membership,
non-host equations, supernova physics and covariance fixed up to shifts
in the fitted nuisance span. Real outlier selection, proxy uncertainty
outside the box, stellar self-screening, other field rules and changes to
the anchors can invalidate it. R22 and the campaign use different
reductions of overlapping observations. No new primary verdict follows.

## Would more Cepheids in these same hosts suffice?

Consider just the **known constant step** on the 32 hosts above. Freeze its
amplitude at $A=C/0.88170611\simeq0.1745441$ mag using the original fit.
Do not rescale the signal when changing the design. This is a fixed-direction
experiment, separate from the worst-case question. A size-0.005 test needs
$D\ge \Phi^{-1}(0.995)+\Phi^{-1}(0.90)\simeq3.857381$ for 90% power.
With unit step $s$ and its fitted residual $r=s-X\hat b$, reject for
$-r^TV^{-1}y/\sqrt{r^TV^{-1}r}>\Phi^{-1}(0.995)$. The minus sign follows
from brightening. Since $r^TV^{-1}X=0$, the statistic is standard Gaussian
under any fitted null and has mean $D$ under the alternative.

Even perfectly measured Cepheids in these hosts leave power below **82.58%**
with the present supernova information. Shift each affected host's distance
to absorb its entire Cepheid step. This makes the stellar rows identical
under the two explanations, and displaces just the corresponding supernova
equations. Fit one free intercept to these 77 rows, giving $D\simeq3.51347$.
This explicit rival bounds the distance to the nearest rival from above.
The supernova covariance has zero cross-block entries here. The ceiling
requires every added stellar measurement to share its host step and have
no noise correlation with the supernovae. Independent geometry or a
within-host stellar signature could break the argument.

Instead, keep the original stellar precision. Allow extra independent
standardized supernovae with 0.1 mag Gaussian error, distributed freely
among these same 37 hosts. Each measures its host modulus plus $M_B$.
In this ideal design **31 events are necessary and sufficient** for 90%
power against this particular alternative. One allocation is 13 in NGC 1365,
five in NGC 4639, four in NGC 3972, two each in NGC 1448, 3447 and 4424,
and one each in M101, NGC 4536 and NGC 7329. Its power exceeds 90.136%.
No allocation of 30 exceeds 89.957%. These are distinct hypothetical
events. Multiple light curves of one explosion cannot supply them.

To see why every smaller allocation fails, let $s$ be the unit step,
$Q(r)=r^TV^{-1}r$ and $a_h$ the row for a new event in host $h$.
For any proposed nuisance vector $b$, minimizing over the nuisance
coefficients for the actual allocation can only decrease the score.

$$
 D_n^2/A^2 \le Q(s-Xb) + 100n\max_h(a_h b)^2 .
$$

[The verification script](design.py) uses a continuous allocation to propose
$b$. Its optimality is immaterial. With $r=s-Xb$, any approximate $u$
and the native scaled eigenvalue floor $m$ described below,

$$
 Q(r) \le 2u^Tr-u^TVu+\|S(r-Vu)\|^2/m.
$$

**Sensitivity to dependence.** Give the extra events in each host pairwise
correlation 0.01 while keeping distinct hosts independent and the new data
independent of the old. Now even 32 events give less than 89.994% power
under any allocation. Adding one extra event in M101 and one in NGC 7329
to the 31 above gives 33 and exceeds 90.14%. To check necessity, a block
of $j$ events with equicorrelation $\rho$ has mean variance
$0.01[1+(j-1)\rho]/j$. Use $f(j)=j/[1+(j-1)\rho]$, with $f(0)=0$.
Replace the last term of the upper bound by the sum of the $n$ largest
increments $100(a_hb)^2[f(j)-f(j-1)]$ over hosts and $1\le j\le n$.
This covers every allocation, since its added information sums exactly
$n$ such terms at the proposed $b$. The 1% correlation is a stress test.

Exact integer products certify the upper bounds. Four [native GLS
fits](design.plumb.in) enclose the original response, the intercept fit
and both feasible designs. Extra rows are scaled by ten for independent
errors and 100 for correlated errors, making the new covariances integral.
Synthetic coefficients stay inside the diagnostic fit.
A diagnostic cut of 488 on the unit-step score
checks the expected conflict. The power proof separately uses the fitted
amplitude enclosure and rational Gaussian integrals.

These are prospective repetitions of the **whole** specified experiment.
They do not give conditional power after seeing the current outcomes.
The model, precision and arbitrary placement are illustrative. No observing
rate, independence in real hosts, unknown-field guarantee or discovery
claim follows.

## Numerical checks and replay

[Plumb](study.py) checks the source hashes, reviewed lock, exact mask
arithmetic, all 17 GLS fits and 23 expectations including a conflict and a
refusal. [Independent QR](projection.py) must reproduce the archived table,
with each fitted mean, variance and score inside its native interval.
The printed decimals in the table are numerical estimates. The native
variance enclosures imply $C/\sigma_k>2.602$ separately and $>1.218$
for the common mask, using $C>0.15389$ mag.

[The external power proof](power_bounds.py) takes rational endpoints of
the native variance and benchmark enclosures. It verifies five conservative
separations and a concrete $g=0.00267$ with size below 0.004999980.
Integrating upper and lower Taylor polynomials of the Gaussian density
with rational arithmetic proves the stated power bracket. All nominal
rates and simulations in the operating calculation are separate numerical
checks. [The sign argument](dual.py) adjusts the selected GLS weights to
be exactly unbiased. Their excess variance above the certified lower
endpoint bounds the squared error in the covariance norm. Represent each
omitted design row by retained rows. Subtract that combination from the
omitted row and apply Cauchy–Schwarz to bound its response error. This
proves strict brightening for all 1,982 altered rows.

[The independent precision check](dual.py)
narrows the common mean difference to $[0.12728448,0.12728489]$ mag.
For candidate weights $u$ and multiplier $h$ put $r=Vu-Xh$. With
$S$ the pinned binary diagonal scaling and $SVS\succeq mI$ from the
dense certificate, the normal equations and Cauchy–Schwarz give

$$
 |u^Ty-e^T\hat q|
 \le \|X^Tu-e\|_1\|\hat q\|_\infty+
 \sqrt{\chi^2_{\min}\|Sr\|_2^2/m}.
$$

The verifier bounds both terms with integer products of the exact
binary32 release values and dyadic proposals. It uses only the native
upper score and coefficient bounds and the lower eigenvalue floor.
It requires less than $10^{-7}$ mag error for each fit individually.

From the study root use the [same dependencies and Plumb source](../cepheid_response/README.md#reproduce).
The two extra files contain published stellar identifiers and field data.
The two generated workspaces together require about 500 MB.

```sh
base=research/stellar_environment
work=$(mktemp -d)
export R22_INPUTS="$work/inputs"
python scripts/fetch_upstream.py "$R22_INPUTS"
curl -fsSL "https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data/table2.tex" -o "$R22_INPUTS/table2.tex"
curl -fsSL "https://raw.githubusercontent.com/marcushogas/Distance-Ladder-Fifth-Force/1028917584506d4c66692ef31cc0e664841c39b3/data/Table_I.txt" -o "$R22_INPUTS/Table_I.txt"
python -B "$base/study.py" --source ../plumb "$R22_INPUTS" "$work/study"
python -B "$base/study.py" --source ../plumb --replay "$R22_INPUTS" "$work/study"
python -B "$base/sensitivity.py" "$R22_INPUTS"
python -B "$base/design.py" --source ../plumb "$R22_INPUTS" "$work/study" "$work/design"
python -B "$base/design.py" --source ../plumb --replay "$R22_INPUTS" "$work/study" "$work/design"
python -B -m unittest discover -s "$base"
```
