# What does the calibrator intercept leave out?

**The same fitted shift can leave very different residuals.** The wide
example and a uniform shift give the same calibrator score to six decimals.
After fitting one intercept to all 77 light curves their χ² values are
205.796 and 57.135. This is a retrospective check of the development
sample. There is no acceptance cut on the residuals.

## Keep the three questions separate

The calibrator and paired scores come from the original fixed audits.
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
cross-covariance with the SN shape bins. The [joint calculation](../stellar_joint/README.md)
restores that block and conditions the 76 residual contrasts on the
retained 21 coordinates. The wide example still scores 147.863 above
the uniform shift in this conditional term. Adding the marginal scores to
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

## Which patterns fit the curves best?

This is a **retrospective search** over one common binary amplitude and
one of the 15 published field and radius choices. Hold the mean shift
fixed and minimize $Q$ at each of the five representative orders. Do
not select on the paired scores. At the printed widths there are
1,826,693 nonempty field and host-set combinations, counting a set once
for each field that allows it. Of these, 1,743,884 reach the benchmark
under the positional weights and cap.

* For the benchmark all five representatives choose 0.4 Mpc potential
  with 31 responders. Screen NGC 3982 in addition to the five screened
  in sharp. The positional step is 0.176260 mag and $Q=59.778$, down
  from 62.360 for sharp and still above 57.135 for uniform. In `q00`
  these scores are 57.651, 61.997 (rematched) and 58.965.
* At the weak target the positional minimum is 50.228 with 12 hosts
  selected by 0.4 Mpc acceleration. All four alternative representatives
  exchange N105A for N1015. That second pattern improves on uniform
  by at least 0.720 in every allowed alternative map.
* Requiring all ten paired galaxies screened at the printed widths
  leaves 119 combinations. None reaches the benchmark. The best
  positional $Q$ for the weak target rises to 99.846 with six hosts.
  At width 1.144 exactly one of 431 combinations reaches the benchmark
  in each order. It is the wide set.

The [results](patterns.csv) list the winners, weights, steps and
attainable changes relative to uniform for each **selected** set. Only
the changes cover every within-host permutation. Selection on the
calibrators prevents interpreting the minima as fresh tests.

The [search](patterns.py) groups sets by the largest lower field edge
$L$ among responders. This edge is unique in each field. It must lie
strictly below every required screened upper edge. Its owner and hosts
with upper edge at or below $L$ must respond. Any remaining eligible
host with lower edge below $L$ is optional. Place responders low and
the others high, with the threshold at the smallest screened upper
edge. This realizes each set including equality on the screened side.

For $W=w^Td>0$ and target $C$, both $W^2$ and
$W^2\Delta Q=C^2d^TPd-2CWd^TPy$ are quadratic in the host indicators.
Bound each coefficient by two integers at most two units apart in
$10^{-12}$ units. Sum these bounds over every subset, check the cap
and enclose the ratio by integer division. Rounding must isolate a
unique best set or the run fails. Recompute its score with the full
rational metric and logarithm enclosure. The independent test groups
by smallest screened upper edge and works on whitened rows.

## Can one host set do well in every order?

Fix a responding set at the printed widths, and rematch its step
separately in every order. Require the cap in all of them. Minimize
the largest **change from uniform at the same order** over the
positional control and all allowed alternatives.

| Target | Required screening beyond anchors | Best field | Hosts | Worst change |
|---|---|---|---:|---:|
| Benchmark | None | Potential, 0.4 Mpc | 31 | +5.454236 |
| Weak | None | Acceleration, 1.4 Mpc | 17 | −3.086343 |
| Weak | Ten paired hosts | Curvature, 0.4 Mpc | 6 | +54.613806 |

The [17-host set](minimax.csv) lowers $Q$ by at least 3.086 in every
order. Requiring all pairs screened removes that possibility.
The amplitudes here depend on the calibration weights. A single
fixed force fraction would pose a different question.

The [synthetic selection experiment](SELECTION.md) shows why the
improvement cannot support a new physical inference on these data.
Under a uniform shift with positional Gaussian covariance, 357 of
100,000 trials attained this gain with the 17 hosts fixed in advance.
Repeating the search on each draw gave 38,750 successes. At fixed
$M_B$ the 17-host example also loses to the uniform benchmark by
4.213 in the full calibrator score because its mean shift is smaller.

The [certificate](minimax.py) starts from each listed set and finds
its worst assignment by rearrangement. Any rival must reach the target
and do at least as well there. Enclosing every mask at that single
assignment leaves 13, 47 and 6 distinct sets respectively, including
the proposed one. Each remaining rival loses at some permitted
assignment in the same orientation, found by its own rearrangement.
An independent check enumerates local permutations for the competing
patterns. The optimization is conditional and retrospective.

[Plumb](minimax.plumb.in) refits the unshifted and selected 77-row
vectors on each of the three limiting assignments. The [row map](attachments.csv)
gives the zero-based release slot on **both** covariance axes for each
light curve. The last three columns correspond to the three table rows.
The [scores](minimax.csv) include the realized threshold, step and
both full residuals at that assignment. The names beginning with
`q` in that file report the worst change within each orientation.

## Reproduce

Use Python 3.12 with NumPy, SciPy and Astropy from this directory.
Use Plumb 0.4.0 or the [study compiler](../../README.md#reproduce-the-audits).
Set `PP_INPUTS` to the external directory with the
[three pinned Pantheon+ files](../pantheon_axes/README.md#reproduce) and
[Table_I.txt](../pantheon_screening/README.md#reproduction).
Set `PLUMB_SOURCE` to the checkout containing the study standard library
and `PLUMB` to the executable. Use a fresh output path for each binary.

```sh
set -e
export PP_INPUTS PLUMB_SOURCE
work=$(mktemp -d)
export PLUMB_RESULT_CACHE_DIR="$work/cache"
python -B -m unittest -v test_residuals
python -B residuals.py --source "$PLUMB_SOURCE" --plumb "$PLUMB" "$PP_INPUTS" "$work/study"
python -B residuals.py --source "$PLUMB_SOURCE" --plumb "$PLUMB" "$PP_INPUTS" "$work/study" --replay
```

[Python](catalogue.py) verifies the source digests, row mapping and
field placements. [Plumb](profiles.plumb.in) applies each correction
to the [input magnitudes](calibrators.plumb.in) and [checks both scores](fit.plumb.in).
[Integer elimination](metric.py) verifies positive definiteness and the
exact inverse of the staged covariance. It brackets the logarithms and
checks the native fit intervals. [Independent tests](test_residuals.py)
whiten the original rows. The [runner](residuals.py) also checks the
ten fixed audits from unchanged model sources. The [lock](reviewed.lock)
binds the staged modules and data. Strict replay uses the same binary,
restages every input, checks all 18 receipts against explicit targets
and compares the 462 signed curve residuals in `$work/study/residuals.csv`.
Running both compilers requires two fresh workspaces.
