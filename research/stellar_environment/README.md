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
against a shift of that size lies between **49.56% and 51.72%**. The bounds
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

1. **Achievable.** Reject if any $d_k/\sigma_k>C/\sigma_k-g$.
   Choose $g$ so that $\sum_k\Phi(g-C/\sigma_k)=0.005$. The union bound
   controls size under both nulls. At least one coordinate really has mean
   $C$ in magnitude units, so power is at least $\Phi(g)$. Other coordinates
   can have arbitrary means. The simpler common subset alone would give
   8.74% power at $C=11.25\log_{10}(1.032)$ mag.
2. **Ceiling.** Choose the 0.4 Mpc potential, put the three anchors at
   their upper field limits, $p_*=-8.05972$, and the hosts at their lower
   limits. This allowed box corner leaves five controls. Give the other 32
   hosts an equal brightening. Their effective weight is 0.88170611.
   The required step is $C/0.88170611$, equivalent to $x=0.03637047$
   in the constant stellar law. A uniform M31 change can be absorbed in
   its free distance column. The LMC and SMC share the printed field range.
   This corner is a construction within the model and has no assigned
   probability. For this $s$, take a null with nuisance coefficients that
   minimize $D^2=\min_b(s-Xb)^TV^{-1}(s-Xb)$. These two simple Gaussian
   means are $D=2.61879948$ apart. The most powerful test between them
   has power $\Phi(D-\Phi^{-1}(0.995))$. Any test valid under every null
   must obey that ceiling at this alternative.

[The operating calculation](sensitivity.py) gives bounds 0.495641 and
0.517137 at 0.15389659 mag. At an illustrative 0.04511843 mag they become
0.015233 and 0.035298. The second amplitude shows sensitivity to the
target. Neither amplitude is a refit of the primary campaign with new
field assignments. For 200,000 common Gaussian draws with seed 2601213,
the first test gave 0.00513 false alarms and 0.497975 power at the constructed
step. The simulation checks implementation. The analytic inequality controls
size. This calculation tests a positive offset against the uniform rival,
without requiring a minimum scientific improvement or an upper acceptance
cut. A stricter discovery criterion can only reduce the attainable power.

The calculation holds periods, metallicity corrections, crowding, membership,
non-host equations, supernova physics and covariance fixed up to shifts
in the fitted nuisance span. Real outlier selection, proxy uncertainty
outside the box, stellar self-screening, other field rules and changes to
the anchors can invalidate it. R22 and the campaign use different
reductions of overlapping observations. No new primary verdict follows.

## Numerical checks and replay

[Plumb](study.py) checks the source hashes, reviewed lock, exact mask
arithmetic, all 17 GLS fits and 22 expectations including a conflict and a
refusal. [Independent QR](projection.py) must reproduce the archived table,
with each fitted mean, variance and score inside its native interval.
The printed decimals in the table are numerical estimates. The native
variance enclosures imply $C/\sigma_k>2.602$ separately and $>1.218$
for the common mask, using $C>0.15389$ mag. The power bounds additionally
use external numerical linear algebra and the Gaussian CDF.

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
The generated workspace requires about 370 MB.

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
python -B -m unittest discover -s "$base"
```
