# Can existing data resolve H(0.7) / H(1.5)?

**Yes, at nearly the requested redshifts.** The most localized pair here gives $H(0.706)/H(1.490)=0.6697$, with a 95% range of **0.6257–0.7152**. Moving to exactly 0.70 and 1.50 needs an assumption about the two short gaps. The interval includes the earlier ΛCDM and quintic predictions. With the distance and calibration assumptions below, the data require both acceleration and deceleration.

[Interactive comparison](results/comparison.html) · [Every fit and its limits](results/scorecard.csv) · [Equations](results/atlas.csv) · [Galaxy overlap](METHODS.md#do-the-galaxy-catalogues-support-the-point-approximation) · [Wider tests](#what-survives-the-wider-tests) · [Elapsed time](#can-the-same-observations-give-the-elapsed-time) · [Cluster gas](#does-cluster-gas-break-the-tie) · [Methods and source map](METHODS.md) · [Replay](#replay)

This is a retrospective Plumb study. It follows the [ESR reproduction](../README.md), [JWST stellar ages](../chronometry/README.md) and [larger equation search](../expansion/README.md). The new fits, comparisons and decisions are development results. The survey list is broad and restricted to products we could identify, pin and interpret. It does not exhaust the literature. The investigators have seen these data. No blind confirmation or discovery significance is claimed.

## What the surveys measure

Take the expanding branch with cosmological redshift, radial distance $D_H=c/H$, and a common positive comoving ruler $r_d$. Then

$$R(z_l,z_h)=\frac{H(z_l)}{H(z_h)}=\frac{(D_H/r_d)_h}{(D_H/r_d)_l}.$$

The ruler cancels. No value for $H_0$ or $r_d$, early physics, flatness, gravitational dynamics or supernova zero point enters that identity. Using the reported values still requires the BAO template, redshift reconstruction, velocity model, selection and effective-redshift approximation to transfer. If the effective rulers differ, the observed ratio acquires a factor $r_{d,l}/r_{d,h}$. A few percent would matter.

|Reduction|Effective redshifts|R|95% range|
|---|---|---:|---:|
|[DESI DR2](https://arxiv.org/abs/2503.14738v3), released covariance|0.706 / 1.484|0.6588|0.6028–0.7163|
|DR2 with [Sanders et al.](https://arxiv.org/abs/2608.27830v2) Table IX, EQ2|0.706 / 1.490|0.6697|0.6257–0.7152|
|[DESI DR1](https://arxiv.org/abs/2411.12021v5) ShapeFit with BAO, likelihood files|0.7058 / 1.4905|0.6385|0.5786–0.7017|
|[SDSS DR16](https://arxiv.org/abs/2007.08991) BAO|0.698 / 1.480|0.6862|0.6209–0.7555|
|DR16 with full shape|0.698 / 1.480|0.6692|0.6147–0.7267|
|[BC03 clocks](https://gitlab.com/mmoresco/CCcovariance/-/tree/881413330a7f1e1e5203607d6964db49b4c6c461), actual rates|0.6797 / 1.363|0.5725|0.3847–0.9745|

These rows overlap. Keep each separate. The two DR2 rows share their denominator, and the galaxy and quasar selections at high redshift overlap. EQ2 narrows the high-redshift window from the broad quasar selection to 1.4–1.6. It gives $13.029\pm0.383$ divided by $19.45535\pm0.33387$. Inverting the Gaussian contrast with zero cross-bin covariance gives a unit-cost range of 0.6471–0.6927. Both earlier offset fits lie inside the 95% interval. At the actual redshifts they predict 0.6414 (ΛCDM), 0.6560 (mixed cubic) and 0.6592 (quintic). Those fits already used the standard DR2 data. [Inputs](results/coordinates.csv) · [Intervals](results/ratios.csv) · [Predictions at each pair](results/points.csv)

* Assume $0\le d\ln H/d\ln(1+z)\le2$ **only in the two gaps**. The original ratio gets multiplied by a factor between $[(1.70/1.706)(2.49/2.50)]^2$ and 1. The resulting 95% envelope is **0.6164–0.7152**. Allow every Gaussian cross-bin correlation and it widens to **0.6014–0.7329**. The earlier ΛCDM and quintic shapes both transport the central estimate to about 0.664. Their near agreement is conditional. [Slopes](results/transport.csv) · [Correlation](results/rho.csv)
* A bin is an estimator over a redshift range. Matching a catalogue's mean redshift is insufficient. [Window tests](results/window.csv) show sensitivity to plausible weights. With fixed illustrative weights and slopes between 0 and 2, even the two exact central values admit point ratios from **0.6326 to 0.6991**. Limiting how quickly the slope changes narrows this to **0.6596–0.6707** at a derivative bound of 2. [Four checked examples](METHODS.md#what-the-finite-redshift-bins-leave-undetermined) show the distinction. The actual response to changes inside each bin remains open. A [smooth counterexample](results/witnesses.csv) changes the point ratio while leaving candle distances almost unchanged. Even exact finitely sampled values allow [unresolved variation](results/ideal.csv) if unrestricted between samples.
* At the nominal target the **shape of the equation** supplies much of the apparent precision. With the expanded fit and a free calibration offset, profiling to Δχ² = 1 gives 0.6323–0.6365 for ΛCDM and 0.6415–0.6628 for the quintic. With 1,805 intervals and a bounded slope, [feasible solutions](results/full_shape.csv) at Δχ² = 3.84 extend from about 0.619 to 0.702. These profile costs have different model spaces and do not define a common confidence level. [Equation profiles](results/profiles.csv) · [Continuous geometric bounds](results/envelopes.csv)

**Two reductions of the same sky.** Repeating our peak fit on two DESI first-year reductions gives 0.6724 and 0.6489. Both wide profiles include the leading predictions and reach a search boundary. There are 121,139 likely quasar matches between eBOSS and DESI, and 138,228 galaxy matches in the BOSS and DESI bins around 0.51. Counting these surveys as independent would overstate the evidence. [Object matches and pair weights](METHODS.md#do-the-galaxy-catalogues-support-the-point-approximation) · [Peak fits](results/versions_ratios.csv)

**Why quasar counts cannot settle this.** In the [DR16Q catalogue](https://arxiv.org/abs/2007.09001), 22,597 and 36,709 quasars fall in bins of width 0.1 around the two BAO redshifts. If their selected comoving densities are equal, these counts and the two transverse distances imply an apparent ratio of 0.559. Splitting on targeting gives 1.274 and 0.219. A large difference remains within the same spectroscopic plates. Matching the radial result needs only a 17% change in effective density. [Selection test](METHODS.md#does-the-number-of-quasars-measure-the-rate-ratio) · [Counts](results/spectra_counts.csv) · [Shared objects](results/spectra_matches.csv)

### Can the same observations give the elapsed time?

Yes, as an **indirect range**. Write $U=D_H/r_d$. Ratios of durations are ratios of $\int U\,d\ln(1+z)$, so the ruler cancels again. Use the narrow DR2 redshift bins and the [split forest posterior](https://doi.org/10.5281/zenodo.22710550), including its mock cross-bin correlations. Assume the redshifts act as point measurements and the log slope of $H$ stays between 0 and 2 over the whole covered interval. Absolute times also need a rate scale. Ten of the 15 correlated clocks lie close enough to a radial measurement for the primary calculation. No early sound horizon is imposed.

|Quantity|95% envelope with adopted covariance|Allow arbitrary correlations|
|---|---:|---:|
|Duration from 2.2 to 1.8 divided by that from 1.5 to 0.7|0.192–0.235|0.182–0.248|
|Duration from 2.2 to 1.8|0.504–0.867 Gyr|0.418–1.123 Gyr|

Omitting the clock at 1.965 changes the first absolute range to 0.501–0.864 Gyr. The shifted continued ΛCDM and free-power fits predict 0.6433 and 0.6388 Gyr. This route cannot resolve 4.5 million years. It also does not determine whether two galaxy samples had the same formation time. [Derivation and coverage](METHODS.md#age-intervals-from-the-new-radial-vectors) · [Clock matches](results/time_match.csv) · [Ranges](results/time_projection.csv) · [Independent sharp-bound calculation](results/time_range.csv)

A new [compact-relic clock](METHODS.md#compact-relics-measure-an-inverse-rate) illustrates a different limitation. Its measured spectral slope permits zero at 95%. With the central stellar calibration and Gaussian errors on the slope, this gives a lower bound of 38.86 km/s/Mpc at 0.15 and no finite upper limit. All 498 fitted points and variants give slopes within 0.33 quoted standard errors.

## A stronger test of an expansion law

Write $t=\ln(1+z)$, $q=d\ln H/dt-1$. Acceleration means $q<0$. In flat FLRW, $d(D_M/r_d)/dt=(1+z)D_H/r_d$. If $q\ge0$ throughout the recent interval, this derivative never increases with $t$. Its running average cannot increase either. Thus the standardized supernova magnitude minus $5\log_{10}[(1+z_{\rm hel})t]$ cannot increase with redshift. This is a calibration-cancelling test in the spirit of [Seikel & Schwarz](https://arxiv.org/abs/0810.4484). See also [reconstruction-free BAO tests](https://arxiv.org/abs/2610.40785).

|Check|Observed|Conditional implication|
|---|---|---|
|[DES-Dovekie](https://arxiv.org/abs/2511.07517), 1,370 DES light curves in 0.10–0.706|High minus low weighted contrast +0.09063 ± 0.01449 mag|Some $q<-0.10$ in 0–0.706|
|Earlier [DES five-year reduction](https://github.com/des-science/DES-SN5YR/tree/e3493cb3b9505fc1f3f392d887364b50dae21439/4_DISTANCES_COVMAT), 1,382 rows|+0.07981 ± 0.01637 mag|Some $q<-0.03$ in the same interval|
|Allow separate field offsets, field-specific rescaling of the reported bias correction and common stretch, colour and host terms|+0.08839 ± 0.01655 mag|Some $q<-0.06$, conditional on the fixed catalogue columns|
|DR2 LRG and [Lyα](https://arxiv.org/abs/2503.14739) radial values at 0.706 and 2.33|$(1+z)D_H/r_d$ falls from 33.191 ± 0.570 to 28.743 ± 0.337|Mean $q>0.03$ over this interval even allowing unknown correlation|

Use a deliberately conservative 4.2 marginal standard errors in these inequalities. The union bound over the named 160 one-sided comparisons is below 0.0027 under their fixed Gaussian assumptions. This accounting is local to the listed contrasts. It cannot account for prior inspection, modelling choices or the entire expression search. A single power law has constant $q$ and fails this combination. Continuity gives a change of sign, with no unique date, transition count or cause. The high-redshift result needs a common ruler. Replacing 2.33 with 1.49 leaves the sign undecided. [Plumb source](native/transition/transition.plumb) · [Receipt](native/transition/proof/receipt.json) · [Derivation and calibration audit](METHODS.md#acceleration-and-calibration)

**Try to break it.** An unknown constant DES versus legacy offset cancels exactly here. An extra redshift-dependent bias of 0.0298 mag in the weighted DES contrast could erase the flat coasting exclusion at this threshold. With a curvature allowance as large as $\Omega_k=1$ the same contrast alone is inconclusive. In Pantheon+ after removing the ladder sample and freeing survey offsets the corresponding contrast is only 0.0491 ± 0.0211 mag. Each supernova release uses a selection and bias-correction pipeline with cosmological assumptions. Those assumptions and the common-ruler transfer remain physical and measurement premises. [Alternative surveys](results/acceleration.csv) · [Depth check](results/depth_check.csv) · [Drift and curvature](results/curvature.csv) · [High-redshift bounds](results/deceleration.csv)

### Does the result depend on flatness?

There is a two-part test that allows **any constant spatial curvature** before the first antipode. Suppose there was no acceleration up to redshift 0.934. Moderate curvature cannot produce the rise in DES-Dovekie distances. More open geometry could, but it would also require a transverse-to-radial distance ratio of at least **1.3319** in the DESI bin at 0.934. The measured ratio is **1.2230**. This test uses one relative supernova contrast and one anisotropy measurement. The absolute supernova calibration and ruler length cancel.

Both inequalities clear 4.2 standard errors using generalized least-squares weights that cancel field offsets, correction rescalings and three catalogue terms. The angular check allows even the worst correlation between the two coordinates. Its transfer to a different history still requires the survey estimator to recover that ratio. An unmodelled **0.0021 mag** shift in this protected contrast erases the first inequality at that threshold. The older DES release falls short. This test is more fragile than the flat one.

If the same ruler transfers to the forest, the mean deceleration parameter from 0.934 to 2.33 exceeds +0.13 by the same rule. Thus a sign change can also be inferred without flatness, conditional on the updated calibration, FLRW distance relations and estimator transfer. [Derivation and stress tests](METHODS.md#allowing-any-spatial-curvature) · [Plumb receipt](native/curved/proof/receipt.json)

## Which equations survived?

**First reproduce the old question.** [Bartlett, Desmond & Ferreira](https://arxiv.org/abs/2211.11461v2) ranked chronometers and Pantheon+ separately. The [saved notebook](https://github.com/DeaglanBartlett/ESR/blob/4eaebe253b044a3f8358fcd20fa1c57db86a34f9/esr/plotting/Paper1_Plots.ipynb) preserves the first ten and two references per table. CC ranks 11–38 and SN ranks 11–36 remain missing here. We replayed five leaders and two references from each. All 56 printed score components agree within 0.005 nat. At CC rank 1 coasting costs 8.364 in negative log likelihood plus 8.026 for description, versus 7.277 plus 16.235 for ΛCDM. At SN rank 1 the self-power costs 706.176 plus 12.046, versus 701.852 plus 21.283 for ΛCDM. The winning compression can accompany a worse fit. [Original likelihood and pins](../README.md#reproducing-the-published-comparison) · [Parity](../parity.csv)

**Then broaden the question.** Use the [fixed menu](../expansion/README.md#which-data-and-which-equations) of 2,128 specifications, including controls, nested forms and duplicates. The expanded panel uses 1,820 DES-Dovekie rows, 15 correlated chronometers and 18 geometry coordinates. The offset fits one additional magnitude shift on the 197 non-DES rows for every candidate. $Q=\chi^2+2k+2L_{\rm menu}$ is our exploratory score within each panel. It charges for fitted parameters and discrete choices. It is different from the published ESR criterion.

|History|Common Δχ²|Common ΔQ|Offset Δχ²|Offset ΔQ|First problem or surviving limitation|
|---|---:|---:|---:|---:|---|
|ΛCDM|0|0|0|0|Passes the ratio. Small refit needed for the older forest with common calibration.|
|Constant H, failure control|+22,972|+22,970|+22,580|+22,578|R = 1 for all amplitudes.|
|ESR CC 1, coasting|+470.68|+468.68|+417.54|+415.54|Passes this pair. Fails the wider radial shape and the sign change.|
|ESR SN 1, self-power|+4,574|+4,572|+4,580|+4,578|Fails even the narrow pair across the normalization range.|
|ESR SN 2, stretch|+164.03|+164.03|+120.74|+120.74|Can recover the pair. Fails the wider fit.|
|CPL|−5.63|−1.63|−0.73|+3.27|Advantage depends on the legacy calibration.|
|Mixed cubic|−3.81|+14.59|−2.03|+16.38|Misses the withheld radial pair with the offset free. Refit recovers it.|
|Quintic inverse rate|−9.10|+9.65|−3.19|+15.56|Misses the withheld pair under both calibrations. Sensitive to the highest quasar bin.|
|Degree 12, pivot 1|−12.49|+19.68|−5.28|+26.90|Best raw common fit. Fails the simultaneous seven-coordinate prediction.|

Differences compare with refitted ΛCDM in the same column. [Fits](results/fits) · [Decision ledger](results/decisions.csv) · [Nuisance limits](results/step_limit.csv)

**Freeze and test.** Omit all rulers and fit clocks and supernovae alone. With the offset free, the narrow radial pair costs 1.70 for ΛCDM, 17.88 for the mixed cubic and 14.97 for the quintic, with a budget of 9. After refitting including the pair, the combined extra costs are 1.61, 2.03 and 1.14. Thus the two flexible predictions fail at those points. Both families can accommodate the observation. [Direct refits](results/radial_refit.csv) · [Native checks](results/radial_checks.csv)

**Look for a common solution.** Apply 19 Gaussian panels and four earlier profile tests as separate restrictions with one shared ruler. Of the 2,128 shapes fitted without ruler data, four clear every check after choosing the amplitude under common calibration and 53 under the offset. Only two do so in both cases. They are nearly coasting curves that cost about 74 extra χ² on the offset training data. At common calibration ΛCDM just misses the older forest. Moving $\Omega_m$ from 0.3305 to 0.3259 costs 0.095 in training χ² and restores compatibility. Keeping the low-redshift BOSS amplitude rule fixed raises that cost to 1.21. All 12 representative histories tried can be refitted to clear the 23 restrictions. ΛCDM has the lowest constrained Q of those twelve in each calibration. [Scale intersections](results/shared.csv) · [Refit witnesses](results/accommodation.csv) · [Native tests](results/shared_native.csv)

**Look for a repeatable improvement.** Remove the pair, high-z forest and masked angular datum together. Freeze the remaining fit and compare all three predictions separately. With the printed unified-tracer data no alternative beats ΛCDM on all three under both calibrations. One quintic does so with a reconstruction from the authors' chains. The reversal turns on a retained quasar bin at z = 1.828. The [evidence audit](METHODS.md#the-unified-tracer-discrepancy) shows why this is an interesting sensitivity and a poor discovery claim.

### What survives the wider tests?

The second exercise trains on the same 15 correlated clocks and 1,820 DES-Dovekie rows with or without the one survey offset. It requires a **single set of parameters and one positive ruler scale** to satisfy overlapping measurements, with separate, unchanged limits. Never add these overlapping likelihoods. Report calibration policies separately. “Both” means the same equation can work with either policy, with its own fit in each.

|Development check|Common|Offset|Both|
|---|---:|---:|---:|
|Frozen shapes, 23 earlier geometry checks|4|53|2|
|Also 28 DR1 peak checks from seven clustering products|3|46|2|
|Also four radial vectors and both within-DES contrasts, 57 checks|1|44|0|
|Refit subject to all 57|249|249|249|
|Extend those fitted points to the split forest at 2.81 unchanged|125|130|117|
|Refit including the 2.81 constraints|213|213|213|
|Also within 3.84 extra training cost and the cluster limits|167|171|155|

[Profile reconstruction](METHODS.md#extending-the-two-point-check) · [Frozen ledger](results/menu_frozen.csv) · [Every attempted refit](results/menu_refit.csv) · [Exclusions beyond optimizer failures](METHODS.md#which-failures-really-extend-to-a-family) · [Continuation](results/high_fit.csv) · [Nearby tests](results/local_summary.csv)

* The two nearly coasting equations that worked at the frozen points fail a simple within-DES check **over their entire coefficient boxes**. Their maximum possible rises are 0.00192 and 0.00030 mag. Even the older DES analysis requires 0.0111 mag at the stated threshold. A single offset between surveys cancels.
* Two actual ESR shapes get through the full refit to 2.5. With $x=1+z$ these are $E^2=\exp(1.06117z)$ and $E^2=x^{x^{0.59370}}$ at the fitted points. They predict $R=0.6541$ and 0.6533. Both just miss the [split forest](https://arxiv.org/abs/2607.19619v3) at 2.81 even after refitting if we continue the same equations and approximate the joint posterior by a Gaussian. Width increases of **3.23% and 0.78%**, respectively, or using either constituent extraction alone, restore compatibility. The [posterior tails](METHODS.md#extrapolation-beyond-25) also weaken this apparent exclusion. Continuation and transfer are additional assumptions.
* Ninety-one of the 213 offset fits have another shape within $10^{-6}$ in maximum log inverse-rate difference on a 1,001-point grid. Count them as specifications. They are far from 213 distinct discoveries.

|History after the wider refit|Common Δχ²|Common ΔQ|Offset Δχ²|Offset ΔQ|Main limitation|
|---|---:|---:|---:|---:|---|
|Flat ΛCDM|0|0|0|0|Lowest Q. One conditional growth conflict below.|
|Free power plus constant|−1.74|+0.26|−0.19|+1.81|Fits with 0.25 dust and a canonical residual. A single adiabatic material component has a pressure problem.|
|CPL|−3.75|+0.25|−0.85|+3.15|Apparent gain shrinks with the survey offset. The fitted equation of state crosses −1.|
|Degree 12, pivot 2|−10.35|+21.83|−4.36|+27.81|Best raw fit. The very sharp local decrease in H is easy to remove.|

These costs include only candles and clocks. Geometry restricts the allowed fits. This differs from the first table above, which puts the expanded geometry in the likelihood. $Q$ is a within-panel complexity diagnostic. All values are differences to that panel's ΛCDM. Neither the 2,128 specifications here nor the original millions of ESR trees are independent trials.

**What causes the improvement?** The most flexible fit reaches about 78.5 km/s/Mpc at zero while dropping sharply as redshift increases. An offset-calibration refit requiring nondecreasing $H$ moves the present rate to 68.8 for only +0.84 in χ². An external check on 617 ZTF light curves penalizes the original bend by 18.52 relative to ΛCDM under one error model and 0.93 if bulk flow and linear drift are free. The original error model fits ΛCDM poorly as well. Five geometric masers flag 42 fixed points across the wider set, all repaired by moving the rate scale. [Cuts, overlap and nuisance tests](METHODS.md#checking-the-sharp-bend-close-to-zero) · [Nearby refits](results/local_refit.csv).

**Can growth break the tie?** Only after specifying more physics. The regular dust and Λ growing mode cannot satisfy three particular inequalities together. The forest sets a matter floor, the quasar measurement requires enough growth at 1.48 and the local velocity analysis caps it at 0.035. At the floor the predicted growth ratio is 0.939 against a required 0.944. A 0.0021 shift in the local measurement removes that necessary-condition gap. The wider six-block thresholds allow the reference. The apparent repair using $f(2.5)=1.5$ is a different initial condition, inconsistent with that growing mode. The [derivation](METHODS.md#a-conditional-obstruction-for-the-regular-λcdm-mode), [Plumb bounds](native/regular/proof/receipt.json) and [velocity substitutions](results/regular_initial.csv) make the sensitivity explicit. This is a reason to examine velocity calibration and template transfer. It gives no reliable preference for a new expansion law.

### Can a more complex equation cover the radial data?

Compare 136 entries in 20 overlapping vectors by their **largest absolute residual in quoted errors**, without adding their likelihoods. Keep the training, geometry, disk and cluster limits, a shared ruler and slopes between 0 and 2. With the offset, the fitted widths are 1.949 for ΛCDM, 1.627 for the quintic and 1.340 for three degree-12 expansions. At 0.51 BOSS and DESI already force 1.340 for any common point prediction. Measured galaxy pair weights can lower that bound to 1.305 under an explicit proxy. This is a different objective from penalized fit quality. [Radial tests](METHODS.md#stress-testing-every-radial-entry) · [Window refits](results/galaxy_refit.csv)

More freedom also permits unstable physical completions. Six flexible scalar histories reach 1.34 and pass the smooth growth checks. For one 224-interval fit the coupled matter perturbation reverses sign at a tested wavelength for every nonnegative initial growth rate, assuming zero initial field perturbations. This breaks that particular completion at those coefficients. [Growth test and limitations](METHODS.md#perturbations-can-reverse-the-conclusion)

## Does cluster gas break the tie?

The gas fractions of [44 relaxed clusters](https://arxiv.org/abs/2111.09343), [14 pressure ratios](https://arxiv.org/abs/2101.09389) and [38 angular distances](https://arxiv.org/abs/astro-ph/0512349) represent about **77 distinct objects**. All 14 pressure clusters also have gas fractions. Treat the reductions separately.

**Same-object test.** Combine gas fraction and pressure to cancel distance. After removing a common calibration, the ratio of geometric mean expansion rates in the lower and higher seven clusters is 0.850. Even assuming independent errors its 95% interval is 0.284–2.274. This probes 0.078–0.539, well below the requested pair. The small aperture response amplifies pressure errors by 5.69. [Derivation and uncertainty](METHODS.md#a-rate-ratio-with-no-physical-ruler)

**A catalogue trap.** At each of three redshifts, two cluster names trace to the opposite numeric rows in [journal Table 1](https://academic.oup.com/view-large/323829498) and the authors' [figure data](https://github.com/abmantz/fgas-2021-paper/blob/ff7262da5e889da1b09e3af07cc8241e66f82292/figure_data/table_z_fgas_M2500.dat). The printed assignments give 0.655. Omitting the three affected joint objects gives 0.816. The profiles and earlier mass measurements favor the numeric names. We used the original angular likelihood unchanged. This does not establish a problem with the authors' cosmological fits. [Audit](METHODS.md#which-clusters-have-the-same-numbers) · [Plumb receipt](native/gas_catalog/proof/receipt.json)

**Common test.** Keep points within 3.84 extra candle and clock cost of ΛCDM. Require the same budget separately for 17 cluster treatments, profiling the common normalization for each. These are exploratory decisions. After the 61 earlier checks, 167 common-calibration and 173 offset fits meet the training budget. Of these, 167 and 171 clear the extra cuts, including the same 155 specifications under both policies. [All costs](results/gas_screen.csv)

Both exceptions occur only with the survey offset. Allowing redshift trends in calibration and depletion improves ΛCDM more than it improves those two fits. With fixed gas parameters the differences are just 1.56 and 0.12. With the trends and both equations and ΛCDM refitted they reach 5.43 and 4.56. A single nearby cluster, Perseus, strongly affects the decision. [Redshift, refit and omission tests](METHODS.md#how-one-nearby-cluster-changes-a-decision) · [Limits of reproduction](METHODS.md#what-do-the-cluster-likelihoods-reproduce) · [Cost receipt](native/gas_profile/proof/receipt.json)

## Can two different rates look identical through a lens?

Yes. In flat geometry let $I=H_0D_M/c$. Replace $I$ by $I/(1+bI)$ and multiply $H$ by $(1+bI)^2$. Every time-delay distance stays the same. If each lens's strength is unknown, the change in shear can be absorbed into the same lens, for **every** source redshift. The [identity and limits](METHODS.md#two-rates-with-identical-lensing-distances) explain why adding more source planes alone cannot settle this.

Two [explicit histories](results/projective_pair.csv) give **0.63430 and 0.64109** with the same present rate, ruler and seed curve. Both clear all 61 geometry and relative-distance requirements and stay within 3.84 of the ΛCDM candle and clock cost under both calibrations. Six time-delay distances agree to machine precision. Separate distances to four deflectors do change, by at most 0.76%. [Lens chains](results/projective_lenses.csv)

* **Weak lensing** gives a useful warning. With the first two MagLim lens bins from [DES Y3](https://arxiv.org/abs/2105.13542v2), a simple lens model costs ΛCDM 6.89 above a freely fitted pair of ratios. Changing only the variation of lens strength across the bins drops it to 0.42. The quintic changes the original cost by just 0.72. A [wider test](METHODS.md#what-if-the-lenses-cover-a-range-of-redshifts) exposes failures of the lens model itself.
* **Candles and radial measurements** can distinguish these two histories. On the same supernovae the higher ratio costs 3.68 extra χ² with a common calibration and gains 0.30 with a fitted offset. Refit the whole family at that ratio using clocks, offset candles and the official DR2 geometry. It costs 2.19 above the free ratio. Replacing the forest reduction alone raises this to 8.26. These are [alternative analyses of shared data](results/projective_refit.csv).
* **A physical assumption can make the distinction sharp.** In flat GR with at least 30% conserved dust today and a residual satisfying the null energy condition, this transformed family requires $R<0.640$ when the adopted forest anisotropy applies. Even without that datum the within-DES acceleration requirement gives $R<0.64105$. [Conditional argument](METHODS.md#how-much-dust-can-the-lens-equivalent-pair-contain) · [Bounds](native/pair_field/proof/receipt.json)

### A completion that makes a growth prediction

Continue the identical equation to a formal dust era in GR, with a smooth canonical field and **no radiation**. Exact dust domination fixes the dust fraction, 0.2761 and 0.2337 respectively. The regular initial condition fixes the growth shape. This deliberately idealized limit cannot provide a sound horizon, a recombination calculation or a CMB prediction. The absolute fluctuation amplitude remains free.

|Velocity treatment, same 61 restrictions|ΛCDM|Lower ratio|Higher ratio|Cost of the lower ratio after refitting|
|---|---|---|---|---:|
|Nominal six growth cuts|Conflict|Fails at point, passes refit|Passes|+6.31|
|Wider six cuts|Passes|Passes|Passes|+0.004|
|Replace Said with linear 6dF reduction|Fails at point, passes refit|Fails at point, passes refit|Passes|+1.03|
|Replace Said with quadratic 6dF variant|No fit found|No fit found|No fit found|Open|

Cost is extra candle and clock χ² at the lower ratio relative to a free ratio, with a survey offset. A pass requires one common amplitude. The [6dF variants](https://arxiv.org/pdf/2509.20235v2#page=8) share galaxies. The authors point out that the quadratic selection model retains a linear velocity field. All rows require transfer of fiducial growth and selection models. The sensitivity is real, the preference for a new law is fragile. [Physical derivation](METHODS.md#fixing-the-dust-and-the-growing-mode-together) · [All starts](results/matter_attempts.csv) · [Refits](results/matter_refit.csv)

## What could separate the survivors?

Prioritize **an independently calibrated sequence of radial measurements** with published response windows, cross-bin covariance and injection tests for smooth changes of expansion. Keep a future release untouched until the equation, nuisance ranges, catalogue overlap audit, calibration version and rejection rule are frozen.

For the offset expanded fits, ΛCDM predicts 0.63438 and the quintic 0.65212 at the exact target. A new independent ratio centred on the quintic would need an uncertainty of about **0.00554** to reach a joint extra cost of 9 against refitted ΛCDM. In the reverse direction the quintic can fit even an exact ΛCDM ratio for only 2.84 extra cost. These are noiseless design calculations. [One-ratio design](results/precision.csv)

The asymmetry persists over many bins. With a free amplitude the quintic can approximate the fitted ΛCDM inverse rate to **0.055% everywhere on 0–2.5**, for 3.36 extra cost on existing data. A thought experiment with 12 independent equal-width bins between 0.1 and 2.5 needs roughly 1.04% fractional precision per bin to challenge ΛCDM if the fitted quintic is true, versus 0.021% in the opposite direction. [Approximation proof](native/approximation/proof/receipt.json) · [Window experiments](results/window_design.csv)

**Against the two simple ESR shapes**, a ratio of mean radial distances in two width-0.2 bins centred at 1.5 and 2.4 is promising. Even with the ten BAO restrictions alone, the nearest allowed log predictions are separated by 0.044. A fresh log standard error below about **0.73%** would separate two three-error bands under those assumptions. [Windows and limits](results/published_windows.csv).

**Against 16 fixed flexible predictions**, the best triple in a search over 2,024 designs has centres 0.3, 1.2 and 2.7 with width 0.2 in redshift. It separates 16 specific predictions from any flat dust-plus-Λ curve at a deterministic log error below 0.00146 per bin per law. In reverse, all 32 refits to simulated exact ΛCDM readings work, whether one keeps the ruler tied or only matches ratios. The largest offset training penalty is **1.47**. A free exponent can even reset to 3 and reproduce ΛCDM identically. No precision on this observable can separate equations at identical parameter limits. [Design](METHODS.md#a-harder-design-and-the-reverse-test) · [Refits](results/window_recovery.csv) · [Receipt](native/recovery/proof/receipt.json)

**For all 155 competitive specifications**, the best triple under a 0.005 bound on each log mean per law is **0.3, 1.7 and 2.7**, again with width 0.2. It separates 101 fixed predictions from every flat ΛCDM curve under both calibrations. Allow a fair refit to simulated readings from the offset ΛCDM reference and 65 of those 101 can imitate it. In all, 118 of 155 can do so under at least one calibration. This is a design calculation using inspected data. [Design, refits and exclusions](METHODS.md#designing-a-measurement-against-the-whole-competitive-set)

**Recommendation.** Scale the measurement work, especially the [unified-tracer discrepancy](METHODS.md#the-unified-tracer-discrepancy), velocity bias and response to changes within redshift bins. Freeze a small number of distinguishable histories and physical completions before opening any future confirmation sample. Keep a shared object and training audit, preserve the full likelihood or simulations of the selection, fix the allowed calibration model independently, and specify what happens to each completion if it fails. A larger grammar alone would mainly add opportunities to fit the same data.

## Replay

Use sibling checkouts of plumb-hubble and Plumb. Pin Plumb at `2c57ef832a1e5e8293961f5b892a61bb356e7b47` and build its release binary. The inputs use the [locked standard library and earlier study sources](dependencies.csv). Run in this directory with a fresh workspace.

```sh
export PLUMB_STD="$(cd ../../../../plumb/std && pwd)"
(cd "$PLUMB_STD/.." && cargo build --locked --release --bin plumb)
binary="$PLUMB_STD/../target/release/plumb"
work=$(mktemp -d)
uv venv --python 3.12.12 "$work/venv"
. "$work/venv/bin/activate"
uv pip install -r requirements.txt
STAGE=direct ./run.sh "$work/quick" "$work/cache" "$binary"
cat "$work/quick/ratios.csv"
STAGE=coverage ./run.sh "$work/coverage" "$work/cache" "$binary" --offline
JOBS=3 ./run.sh "$work/full" "$work/cache" "$binary"
python parity.py "$work/full"
```

For an archive-only replay use the same environment and run the following after installing dependencies. The source step only needs to run once per cache.

```sh
STAGE=sources ./run.sh "$work/pins" "$work/cache" "$binary"
STAGE=selected ./run.sh results "$work/cache" "$binary" --offline
STAGE=diagnostics ./run.sh results "$work/cache" "$binary" --offline
```

Use `STAGE=gas` to re-evaluate the cluster observations at the archived earlier and refitted points. It copies the ten necessary tables into a fresh workspace and compares the new outputs to the archive. The full study additionally regenerates the fits and checks the 61 earlier restrictions at each new point. The second command below is optional and compiles the authors' pinned C++ source in a temporary directory.

```sh
STAGE=gas ./run.sh "$work/gas" "$work/cache" "$binary"
python gas_external.py --cache "$work/cache" --out "$work/gas" --offline
```

The quick stage downloads the ratio dependencies. The coverage stage uses archived numerical inputs offline to check the radial network and dust limits. A full run needs a C++17 compiler and checks 6,278 pinned inputs or extracts across the [core set](results/sources.csv), [geometry](results/additional_sources.csv), [DES](results/candle_sources.csv), [DR1 counts](results/cluster_sources.csv), [high-redshift material](results/high_sources.csv), [local light curves](results/local_sources.csv), [velocity studies](results/pv_sources.csv), [figure sources](results/figure_sources.csv), [the quasar catalogue](results/spectra_sources.csv), [shear](results/shear_sources.csv), [cluster gas](results/gas_sources.csv), [galaxy samples](results/galaxy_sources.csv) and [alternate reductions](results/versions_sources.csv). Counts include thousands of mock files, many packed together. These are not independent observations. Allow about 3 GiB for the cache and additional space for a full run. Add `--offline` after populating the cache. Use the quick command first. Computing every reduction and checking all Plumb projects takes hours.

The [replay inventory](results/receipts.csv) records all 851 locked production projects. The [archive](native) contains 168 complete representative projects. A full run generates and replays all projects, the [interactive figure](results/comparison.html) and the numerical tables. `STAGE=check` replays an existing full output. `STAGE=diagnostics` separately replays [twelve failed attempts](diagnostics). [What Plumb checked](METHODS.md#reading-the-verification-record) · [Study assumptions](METHODS.md#verification-boundaries)
