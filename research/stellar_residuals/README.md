# What does the calibrator intercept leave out?

**The same fitted shift can leave very different residuals.** The wide
example and a uniform shift give the same calibrator score to six decimals.
After fitting one intercept to all 77 light curves their χ² values are
205.796 and 57.135. This is a retrospective check of the development
sample. There is no acceptance cut on the residuals.

## Keep the three questions separate

The first two score columns below come from the original fixed audits.
The primary calibration budget is 9 and the separate paired budget is 18.
All five primary points return `accommodation`. The paired results are
`consistent` for uniform and sharp, `unaffected` for weak and wide, and
`contradicted` for first. The last two columns use the 77-row marginal.
Each entry uses all repeated light curves and the full covariance.

| Fixed case | Responding hosts | Mean shift (mag) | Calibrator | Paired | Free intercept | Fixed $M_B$ |
|---|---:|---:|---:|---:|---:|---:|
| Unshifted control | 0 | 0 | — | — | 57.135 | 85.068 |
| Uniform | 37 | 0.153897 | 0.030051 | 13.258813 | 57.135 | 57.165 |
| Sharp | 32 | 0.153897 | 0.030051 | 15.409264 | 62.360 | 62.390 |
| Weak | 7 | 0.069916 | 8.778703 | 5.059710 | 106.441 | 115.219 |
| First | 8 | 0.153897 | 0.030051 | 62.170656 | 215.492 | 215.522 |
| Wide | 9 | 0.153897 | 0.030051 | 5.059710 | 205.796 | 205.826 |

[Uniform](../stellar_calibration/models.plumb) uses the screened point at
$x=0.032$. [Sharp](../pantheon_screening/models.plumb.in) is the
`matched` 0.4 Mpc potential example. [Weak, first and wide](../pantheon_screening/examples.plumb.in)
use 50 Mpc acceleration and 0.4 Mpc curvature at the
[specified corners](../pantheon_screening/TARGETS.md) with widths
1, 1.024 and 1.144. Weak here leaves all ten paired galaxies screened.
[Audit statuses](compressed.csv) and [full fit results](profiles.csv)
retain the fixed force fractions exactly as printed in the models.

## Reconstruct the residuals

Take all 77 `IS_CALIBRATOR` rows of the original
[Pantheon+ release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR).
Use $y_i=m_{b,i}^{\rm corr}-\mathrm{CEPH\_DIST}_i$ in mag and the
symmetrized binary64 STAT+SYS principal block $V$ in mag², in release
order. [Match by event](../pantheon_screening/hosts.csv) to the 42 SNe
in 37 hosts in [Riess et al., Table 6](https://arxiv.org/pdf/2112.04510v3#page=30).
The no-SN modulus independently identifies each host to 0.002 mag.

For an active host add $a=11.25\log_{10}(1+x)$ mag to its published
Cepheid modulus. Thus the corrected vector is $r=y-a d$ for the
binary indicator $d$. This assumes the [average response](https://arxiv.org/pdf/1907.03778v4#page=10)
at fixed sample, distance fits, slopes, colours, standardized SN luminosity
and covariance. For the environmental examples use a [strict threshold](https://arxiv.org/pdf/2512.14814v1#page=5)
in one [log field](https://github.com/marcushogas/Distance-Ladder-Fifth-Force/blob/1028917584506d4c66692ef31cc0e664841c39b3/data/Table_I.txt),
with MW, LMC and NGC 4258 screened. The marginal field box has no known
joint coverage. The common step and $0\le x\le0.15$ are conditional assumptions.

With $v=(1^TV^{-1}1)^{-1}$ and $w=vV^{-1}1$, the fitted magnitude
is $\hat M=w^Tr$. Define $P=V^{-1}-ww^T/v$. Completing the square gives

$$
(r-M_B1)^TV^{-1}(r-M_B1)=\underbrace{r^TPr}_{Q}
   +\frac{(\hat M-M_B)^2}{v}.
$$

The [calibrator summary](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/std/astronomy/supernovae/pantheon_plus.plumb)
retains the second term up to stored rounding. A common shift disappears
from $Q$ because $P1=0$. The fixed comparison uses $M_B=-19.408$ mag.
A prespecified Gaussian experiment would have 76 residual degrees of
freedom after fitting the intercept and 77 at a fixed point.

The paired distances reuse observations. The primary also retains a
cross-covariance with the SN shape bins. Adding these diagnostics to
either score as independent evidence would double count data. A new
test would need an outcome-independent choice of model, ordering,
selection and decision rule, the selection response and a joint covariance
or genuinely independent sample. These calculations change no verdict.

## What survives a change of row order?

The positional control follows the [released likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py#L33-L113).
The [alternative](../pantheon_axes/README.md#how-much-of-the-map-is-identified)
attaches both covariance axes within equal printed redshifts, subject
to both plotted errors and a continuous nonnegative extra calibrator
error. Plotting errors enter only this identity test. The candidate
`q00` and the other permitted maps are sensitivity calculations. The
historical attachment is unconfirmed.

The [enumeration](orders.py) recovers 10 singletons, 17 pairs, seven
triples and three quadruples of calibrator slots, with all within-tie
permutations allowed, giving $(2!)^{17}(3!)^7(4!)^3=507{,}227{,}047{,}723{,}008$
maps. Only two pairs mix hosts. The two bits after `q` flip rows 11/12
and 84/85 relative to the [candidate](../pantheon_axes/candidate-order.csv),
counting from zero. The [results](orders.csv) give $Q$ for each
representative assignment. Fixed here holds $x$ at its published value.
Rematching sets $a=C/(w^Td)$ for the **77-row** weights of the new order.
Use the uniform benchmark for sharp, first and wide, and the original
positional sharp weight times $11.25\log_{10}(1.016)$ for weak. First
cannot reach the benchmark at the cap in any alternative order.

For every allowed map in one orientation, let $H$ average the curves
of each host with equal weights and let $K=HVH^T$. Both $Hr$ and $K$
are invariant under every remaining permutation. For any intercept $m$,
$e=r-m1$ satisfies

$$
e^TV^{-1}e\ \ge\ (He)^TK^{-1}(He).
$$

Subtract $VH^TK^{-1}He$ from $e$. Its squared $V^{-1}$ norm is exactly
the difference. Minimizing each side separately proves the 37-host
lower bound on $Q$. This step loses information within hosts.

* For wide, subtract the mean of the 28 screened host means from the
  mean of the nine responding ones. The [observed contrast](contrast.csv)
  is +0.060383 mag with standard deviation 0.065155 positional and
  0.064516 for every alternative. The fixed step is 0.651380 mag.
* The 37-host bound is **162.782736** positional. Across all alternatives
  it is at least **160.851069** for the same step. Rematching requires
  0.679571 mag and raises the common lower bound to **173.056273**.
  The original primary verdict applies only to the positional point.

[Plumb](bounds.plumb.in) checks these six-decimal lower bounds directly
on $V$. For each one Python supplies an integer vector $z$, constant
within each host, derived by rounding and centering the lifted host
contrast. For $z^T1=0$, Cauchy–Schwarz gives
$Q\ge(z^Tr)^2/(z^TVz)$. Plumb verifies centering, the signs needed for
outward rounding and each squared inequality. The correspondence of
these vectors to the release, completeness of the maps and the linear
algebra argument remain external checks.

## Exact changes relative to uniform

At the same order, $Q(a)-Q(0)=a^2d^TPd-2a(Pd)^Ty$. Hold the mixed
ties fixed. Permuting both covariance axes within a remaining tie is
equivalent to permuting $y$ there and leaving $V$ fixed. The mask and
its GLS weight stay fixed. Sorting the magnitudes in the same order as
$Pd$ in each tie maximizes the dot product and minimizes this change.
Reversing the sort maximizes the change. Every such assignment is
attainable. This cancels the order-dependent baseline only for the
**difference** in scores.

Across the alternatives [the extrema](changes.csv) for sharp range
from −0.079435 to +7.699987 at the printed step. At the same mean
shift they range from +0.087077 to +8.281250. For weak, first and wide
the fixed-step increases are at least 35.815, 129.215 and 126.061.
Rematching wide gives an increase of at least **138.304**.
These are sensitivity bounds. The residuals cannot identify the
historical order.

## Reproduce

From this directory use Python 3.12 with NumPy, SciPy and Astropy and
Plumb 0.4.0 or the [study compiler](../../README.md#reproduce-the-audits).
Set `PP_INPUTS` to the external directory with the
[three pinned Pantheon+ files](../pantheon_axes/README.md#reproduce) and
[Table_I.txt](../pantheon_screening/README.md#reproduction).
Set `PLUMB_SOURCE` to the checkout containing the study standard library
and `PLUMB` to the executable. Use a fresh output path for each binary.

```sh
export PP_INPUTS PLUMB_SOURCE
work=$(mktemp -d)
python -B -m unittest -v test_residuals
python -B residuals.py --source "$PLUMB_SOURCE" --plumb "$PLUMB" "$PP_INPUTS" "$work/study"
python -B residuals.py --source "$PLUMB_SOURCE" --plumb "$PLUMB" "$PP_INPUTS" "$work/study" --replay
```

[Python](catalogue.py) verifies the source digests, row mapping and
field placements. [Plumb](profiles.plumb.in) applies each correction
directly to the two magnitude columns and [checks both scores](fit.plumb.in).
[Integer elimination](metric.py) verifies positive definiteness and the
exact inverse of the staged covariance. It brackets the logarithms and
checks the native fit intervals. [Independent tests](test_residuals.py)
whiten the original rows. The [runner](residuals.py) also checks the
ten fixed audits from unchanged model sources. The [lock](reviewed.lock)
binds the staged modules and data. Replay restages every input and
rechecks the 462 signed curve residuals in `$work/study/residuals.csv`.
