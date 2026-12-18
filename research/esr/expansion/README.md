# How much expansion history can the data identify?

**A larger function search improves the fit. It has yet to improve predictions reliably.** The best raw fit uses 13 continuous parameters and misses a withheld pair of high-redshift distances badly. A single relative shift of the two supernova subsamples removes most of the case for changing the expansion law. The data still allow quite different histories around redshift two. All times below are model calculations or stellar-age estimates unless explicitly labelled hypothetical.

The [subsequent rate-ratio study](../ratio/README.md) revisits the proposed radial test with narrower bins, more surveys, simultaneous omissions, finite windows and alternative calibrations. Results below refer to the earlier selection and observations.

**What can be measured now?** The spectra give a change in stellar ages. Selection alone moves that estimate by hundreds of Myr. The fitted square-root law and ΛCDM differ by just 1.8 Myr over z = 1.8–2.2 once the supernova offset is free. Even a uniform ±45 Myr guarantee fails for some smooth, calibrated histories with the present errors. The [counterexample](#two-obstructions-to-a-more-precise-answer) spells out the data and assumptions. A [separate test](#what-even-noiseless-sampling-misses) isolates what changes when a rate at one redshift replaces a finite time measurement.

**Would a perfect clock settle it?** A hypothetical 680 Myr fits all 383 passing points across the two calibrations by changing H₀ alone. Requiring consistency with five maser distances reduces this to 61. Refitting the shapes brings the count back to 327. For ΛCDM the outcome hinges on the supernova calibration and the choice to impose a separate compressed SN budget. [What breaks the degeneracy](#can-existing-absolute-distances-break-that-result).

**What survived?** In this original panel, across all 2,128 choices, none predicts all three omitted groups better than ΛCDM under either calibration. The simplest repeated improvement recovers a known pressure law. Trained on supernovae alone it predicts clocks and radial distances a little worse than allowing one calibration offset at the same parameter count. A broader search on these outcomes has low priority. The most useful next inputs are a relative calibration from independent objects and a new measurement of the redshift dependence of expansion.

This is separate from [the published ESR comparison](../README.md) and [our direct JWST reduction](../chronometry/README.md). Every observation here is development data or a retrospective external check. The [initial protocol](design.md) preceded the fits in this directory. We added a [second grammar](monotone.md), a [population check](mass.md), physical constraints, measurement variants and observation design after inspecting results. There is no fresh confirmation set. The 2,128 entries are functional specifications, with nesting and duplicates. They do not constitute 2,128 independent tests or theories.

* [What changed the ranking](#what-changed-the-ranking)
* [Which data and which equations](#which-data-and-which-equations)
* [What broke on omitted data](#what-broke-on-omitted-data)
* [Which exclusions survive refitting](#which-exclusions-survive-refitting)
* [What the extra term predicts](#what-the-extra-term-predicts)
* [How well can we time redshift two](#how-well-can-we-time-redshift-two)
  * [What even noiseless sampling misses](#what-even-noiseless-sampling-misses)
  * [What if the clock were perfect?](#what-if-the-clock-were-perfect)
  * [Can existing absolute distances break that result?](#can-existing-absolute-distances-break-that-result)
  * [Would many precise ages help?](#would-many-precise-ages-help)
* [Which clocks measure the same thing](#which-clocks-measure-the-same-thing)
* [Can a field generate the quintic](#can-a-field-generate-the-quintic)
* [What Plumb checked](#what-plumb-checked)
* [Reproduce](#reproduce)

## What changed the ranking

The primary fit uses 1,820 DES-Dovekie light curves, 15 correlated chronometer rates and 13 DESI DR2 BAO coordinates with a free common ruler amplitude. The second fit adds one free magnitude offset on all 197 non-DES legacy rows, for **every** expression. Lower is better. Differences are relative to the refitted flat dust + Λ control in the same column. Q charges continuous and discrete choices separately from fit. Refer to the [main fits](results/fits/des.csv), [offset fits](results/fits/des_step.csv), [second grammar](results/roots/des.csv) and [its offset fits](results/roots/des_step.csv). Rows keep the same equation across both panels.

|History|k|Common Δχ²|Common ΔQ|Offset Δχ²|Offset ΔQ|First problem or surviving limitation|
|---|---:|---:|---:|---:|---:|---|
|ΛCDM|2|0|0|0|0|Passes the three point budgets. Changes with calibration.|
|ESR SN rank 2, `stretch`|2|+136.45|+136.45|+102.87|+102.87|Fails SN shape and conditional geometry even after refit.|
|CPL, evolving equation of state|4|−6.92|−2.92|−0.41|+3.59|Lowest common Q. Advantage disappears with the offset.|
|Increasing quadratic `p1_34`|3|−6.95|+7.76|+0.48|+15.20|Fit advantage vanishes after changing the calibration.|
|Square root `p2_17`|3|−6.21|+8.50|−0.30|+14.41|Known pressure law. Better explained by the offset in the shape test.|
|Mixed cubic `p1_148`|4|−4.67|+13.73|−1.95|+16.46|Both point budgets pass. Shifted no-BAO fit misses DR16. Refit possible.|
|Quintic `b4_05_12345`|6|−10.03|+8.72|−3.15|+15.60|Passes the point budgets. Poor Lyα forecast. Physical restriction below.|
|Degree 12 `b5_12_123456789abc`|13|−14.18|+17.99|−6.07|+26.11|Passes the point budgets. H falls at low z, three coefficients hit the floor, poor forecast.|
|Constant H|1|+15558.64|+15556.64|+15167.11|+15165.11|Known failure. Even the clock block conflicts.|

The two reference χ² values are 1651.508 and 1643.086. H₀ changes from 68.321 to 68.669 km/s/Mpc, Ωₘ from 0.3063 to 0.2983. In the common fit the quintic gives a concrete example of a more complex equation. With x = 1+z, u = 1.4 z/x, and B the Bernstein polynomials defined below,

$$
H(z)=\frac{65.97827\,x^2}{\sum_{j=0}^5 q_j B_{j,5}(u)},\qquad
q=(1,1.023096,1.805025,1.441126,2.595808,3.176143).
$$

H is in km/s/Mpc. This is the best Q among the first menu's fits with at least four shape parameters. The corresponding **reselected** offset fit uses a different quartic. Even the simple increasing H = 67.26410 (1 + 0.579332 z + 0.209240 z²) captures most of the common-fit gain. The raw degree-12 curve starts at 79.03 and dips to 65.48. Every primary-menu raw winner across [14 panels](results/summary.csv) has a decreasing segment on the numerical screen. Positivity of H alone permits that.

### Supernova calibration versus expansion

* Adding +0.03725 mag to the legacy prediction improves ΛCDM by 8.42. [Holding the shape fixed](results/step.csv) gives 7.41 of that improvement, with 1.01 more after refitting. The final SN, clock and BAO gains are +7.49, −0.07 and +1.00. Of the squared change in whitened SN shape from ΛCDM, [81.6% for CPL and 76.6% for the quintic](results/projection.csv) lies along this one relative shift after projecting out the common intercept. Only [10 legacy and two DES rows](results/local_step.csv) lie in the redshift overlap. The same offset test reverses the Q ranking without BAO or with a separate amplitude at each BAO redshift. Using only the 1,623 DES rows also selects ΛCDM.
* A [matched-event check](results/same_events.csv) differences DES distance modulus minus Pantheon+ corrected apparent magnitude, legacy minus DES. This cancels a common intercept and, at identical redshift, **any** cosmological distance. Match literal CID and survey, require both |ΔzHD| and |ΔzHEL| ≤ 0.001. On 75 + 146 events the contrast is +0.03748 mag, or +0.03721 after the small ΛCDM redshift correction. At 0.0001 it is +0.03885. The [survey split](results/matched_groups.csv) matters. The 56 Foundation events contribute +0.0503 versus −0.0014 for the other 19. [Removing the matched rows](results/removed.csv) leaves a fitted step near +0.0393.
* This cannot assign fault to one survey. Selection, light-curve fitting, bias correction and shared calibration enter both reductions. With unknown cross-covariance, Cauchy bounds alone allow a standard deviation between 0.00568 and 0.06118 mag. On [74 + 143 triple matches](results/release_contrasts.csv) the old DES minus Pantheon+ contrast was already +0.02757. The update adds +0.00694. Replacing Pantheon+ with the Hoyt mean correction moves the new contrast from +0.03451 to +0.02013.
* We use no independent prior from these events. With the same weights, [the released covariance](results/budgets.csv) gives 0.01205 mag along the step, versus 0.01038 statistical alone. The square root of the variance difference is 0.00612 mag. As a [stress test](results/allowance.csv), an **extra** Gaussian allowance beyond that covariance with width 0.00997 mag already brings CPL level with ΛCDM on Q. This width was solved for after fitting. It is neither a measured calibration uncertainty nor an instruction to inflate the errors.

### Search optimism

[512 Gaussian draws per calibration](results/monotone_optimism.csv) refit the reference and reselect across both menus under that calibration's fitted ΛCDM. The best raw gain is at least as large as observed in **53/512** common and **407/512** offset draws. The best penalized gain, including controls, is reached in 17/512 and 512/512 respectively. [First menu](results/optimism.csv) · [simulator](nulls.py) · [extension](monotone_nulls.py). The simulations use the whitened sufficient coordinates, dropping a common orthogonal constant. They quantify search flexibility for these specified menus and noise models. They do not account for choosing the data, the added grammar after inspection, the preceding millions of ESR expressions or our other analyses. No global significance follows.

## Which data and which equations

All rates here use km/s/Mpc. The tested domain is **0 ≤ z ≤ 2.5**, positive expanding branch, no early or future extension. Define r=H₀/H, I(z)=∫₀ᶻ r(s) ds and K=977.792… Gyr km/s/Mpc. Cosmic elapsed time is K/H₀ times the integral of r(z)/(1+z). **Flat FLRW**, cosmological redshift, standard photon propagation and distance duality give D_M=c I/H₀ and D_L=(1+z_hel) D_M(z_HD). The SN observable is one intercept plus 5 log₁₀[(1+z_hel) I(z_HD)] and the specified optional shift. These are measurement bridges. A supplied H alone fixes neither perturbations nor a sound horizon.

|Block|Treatment|Boundary|
|---|---|---|
|[DES-Dovekie](https://arxiv.org/abs/2511.07517)|Released full precision matrix, fit intercept. Legacy means survey ID other than 10. Marginalize discarded rows by Schur complement of precision.|Retain the survey reductions and bias corrections. No refitting of light curves or retraining of selection.|
|[Pantheon+](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b)|Replace DES. Use zHD > 0.01 and remove every CID flagged in either calibrators or SH0ES Hubble flow. 1,298 rows, 1,228 CIDs. Optional LOSS2 step, Hoyt mean change or 77 calibrator rows with Cepheid distances and full cross-covariance, in separate panels.|[Overlap](results/overlap.csv) includes 223 shared literal IDs in the shape comparison, 221 close redshift matches. No joint DES and Pantheon likelihood. Default positional covariance, [alternate axis audit](../../pantheon_axes/) for the resolution bound.|
|[Moresco BC03](https://gitlab.com/mmoresco/CCcovariance/-/tree/881413330a7f1e1e5203607d6964db49b4c6c461)|Plumb's released 15 rows with dense IMF and stellar population synthesis responses. Replace the corresponding 15 ESR entries, including 0.445 → 0.4497. Add the other 17 diagonal rows only in `des_32`.|Galaxy formation and ageing must trace proper time. Missing cross-covariances in the extension. A separate bounded-response scenario replaces the two Gaussian responses.|
|[DESI DR2 galaxies](https://arxiv.org/abs/2503.14738) and [Lyα](https://arxiv.org/abs/2503.14739)|Use the [pinned vector](https://github.com/CobayaSampler/bao_data/tree/b7b8a36e9bccb063081f811f323cada21ab5fbdd) and Plumb covariance including radial and transverse 0.003 Lyα dilation uncertainties. Respect final D_H then D_M axis order. Fit one positive A=c/(H₀ r_d), so D_H/r_d=A r, D_M/r_d=A I, D_V/r_d=A(z I²r)^(1/3).|No prior on r_d. Also use one amplitude per z, retaining only angular/radial information (AP), or drop the block. Template, redshift windows and extraction remain conditional, especially for large distortions. No CMB, recombination, BBN or early-growth credit.|

Block independence **within** the declared fits is an assumption, including cross-survey selection and large-scale structure. The [input reader](observations.py) reuses Plumb Hubble's Pantheon, DES and upstream-fetch modules. [Panels](search.py) include 14 primary variants, six omission fits and six fits replacing the clocks with ages. [Alternate grammar](monotone.py) covers six principal panels and all six omissions. No adding overlapping panels together.

### Function menu and likelihood

[First menu](histories.py) uses 10 histories from the ESR pilot (including the reference), constant H and CPL. For CPL, E²=Ωₘx³+(1−Ωₘ)x^{3(1+w₀+wₐ)} exp(−3wₐ z/x) where E=H/H₀. The other 1,596 choices use

$$
J_p(z)=\int_0^z(1+s)^{-1-p}ds,\quad u=J_p(z)/J_p(2.5),\quad
r=x^{-1-p}\sum_{j=0}^{n} q_j {n\choose j}u^j(1-u)^{n-j}.
$$

p ranges over −1, −½, 0, ½, 1, 2 in index order, n over 1 through 6, 8, 10 and 12. q₀ and omitted terms equal 1. Free q lie in [0.02,50]. Labels show the p index, degree and free indices (a,b,c mean 10,11,12). Positive coefficients ensure a real pole-free function and H(0)=H₀. I is analytic by an incomplete beta integral, also rendered as a [polynomial primitive](render.py) in Plumb. [Second menu](monotone.md) adds 520 nondecreasing positive roots of sums, including an exact ΛCDM submodel. H₀∈[40,110] throughout. Shape parameters are dimensionless in the chosen units.

Minimize the sum of squared whitened residuals. [Fit code](fitting.py) profiles linear nuisances analytically. QR retains the fitted subspace for log(I/z) on 80 Chebyshev nodes in log x. [Direct check](results/screen.csv) evaluates the actual light-curve coordinates. Worst first-menu difference from direct χ² over DES, DES with offset and Pantheon+ is below 3×10⁻¹⁰. The second menu's [worst discrepancy](results/monotone_checks.csv) is 3.11×10⁻⁶ or less. The nested control recovers the reference to 10⁻⁷ or better. [Restarts](results/multistart.csv) check local stability. None of these checks proves global optimality.

Q=χ²+2k+2 ln N. Count H₀ and shape parameters in k. Omit common nuisance counts within each comparison. Give each control and the menu branch equal entry mass. Inside the polynomial branch choose p, degree, permitted support size and subset uniformly in order. N is the reciprocal product probability. Within the second branch N=4×4×binom(9,support size). This choice charges flexibility even at bounds. It differs from both the published ESR code length and Plumb's structural price. The separate score and fit columns allow other penalties to be inspected.

## What broke on omitted data

[Validation](validation.py) removes the Lyα pair at 2.33, clocks above 1.15, or SN at zHD ≥ 0.8, one group at a time. **Refit and reselect** on the rest, freeze the nuisance parameters too. With model minus observation residuals e, the omission cost uses e_B−C_BA C_AA⁻¹ e_A and covariance C_BB−C_BA C_AA⁻¹ C_AB. [First menu](results/heldout.csv) · [second menu](results/monotone_folds.csv). Rows marked `post_` inspect an already interesting family. No use as confirmation.

|Fit without Lyα, common calibration|Frozen Lyα χ²|What happens if we reopen the missing observations|
|---|---:|---|
|ΛCDM|2.31|Reference|
|CPL|2.48|Similar forecast|
|Q winner, exponential|84.19|Reselection failed|
|Raw degree 12|196.68|Falls to 0.057 for only 0.201 extra training χ²|
|Quintic, inspected afterwards|14.47|Falls to 0.00058 for 0.067 extra training χ²|
|ESR stretch|388.06|Best found with 9 extra training χ² still costs 211.35|
|Second-menu Q winner `p1_4`|21.70|The post-hoc quadratic's 0.017 is not the forecast of the selection rule|

The [refits](results/refits.csv) distinguish failure to **predict** from exclusion of a family. In particular the degree-12 curve buys a large change in the omitted observation essentially for free. With the offset, the Q rule picks ΛCDM for this fold, χ²=0.21. The raw winner still gives 194.54. When training with **no BAO**, [profiling each BAO redshift amplitude](results/geometry.csv) gives AP costs of 8.77 for ΛCDM and 149.44 for stretch. The old SN-only stretched history is a poor match under this transfer, even with no absolute ruler.

### Does any equation predict all three omitted groups better?

[Each of the 2,128 forms](results/transfer.csv) had the same three groups removed, one at a time, under both calibrations. [Code](transfer.py) scores the conditional residual as $\|L^{-1}(P e)_B\|^2$ where $P=C^{-1}$ and $L L^T=P_{BB}$. Columns ending in `_lya`, `_clocks` and `_sn` give excess conditional χ² over the matching reference. The columns ending in `_chi2` and `_Q` likewise give differences for the full fit. The time column is in Gyr. Direct covariance-based scores agree within 10⁻⁶ on the cross-checks.

**No form wins all three in either calibration** at a numerical separation of 10⁻⁵. With a common zero point 169 win two, 402 win one and 1,557 win none. With the offset the counts are 216, 663 and 1,249. No form wins more than four of the six. The six scores reuse observations. They are diagnostic contrasts, with no summed probability.

We then asked which alternatives were at most one unit of χ² worse on every omission. This is an **after-the-fact** tolerance. ΛCDM and `p2_1` agree to 1.2×10⁻⁶. Five further labels meet it. All five improve the raw fit under both calibrations, lose on Q and pass both three-block Plumb comparisons.

* [Four labels](results/near_fits.csv) reduce to `p2_17` within a coefficient threshold of 10⁻⁸ on the common fit. With the offset, returning to the exact reference costs only 0.30–0.35 χ² for each. The [square-root law](#what-the-extra-term-predicts) is the simplest representative.
* `p1_148` has the smallest worst loss among those five (+0.320). It uses $E=1+a(x^3-1)+b(x^2-1)+c(z/x)^2$. The fitted $(H_0,a,b,c)$ changes from (67.915, 0, 0.22023, 0.48149) to (69.764, 0.04218, 0, 1.75612) with a +0.05821 mag shift. Zeros here are boundary fits. The term controlling the largest power of x changes. [Profiling](results/near_profiles.csv) H(0.7)/H(1.5) with the offset gives 0.65041 with range 0.64368–0.65317 at Δχ²=1, versus 0.63344–0.63805 for ΛCDM. At Δχ²=9 they overlap. [Endpoint witnesses](results/near_points.csv) · [pair omissions](results/root_pairs.csv). Removing both nearby DESI bins and predicting their full coordinates saves 2.03 or 1.92 χ². Removing the comparable BC03 clock pair instead costs an extra 0.15 or 0.32. The next test exposes a further difficulty.

## Which exclusions survive refitting

[Train without any BAO](eboss.py), using supernovae and clocks. Test the two eBOSS DR16 radial measurements from luminous red galaxies and quasars. For $Y=D_H/r_d$, a common ruler implies $R=H(0.698)/H(1.48)=Y_h/Y_l$. Use the geometry marginals of the Plumb BAO plus full-shape vectors and the [pinned BAO-only extraction](https://github.com/CobayaSampler/bao_data/tree/b7b8a36e9bccb063081f811f323cada21ab5fbdd) as alternatives. Profile one positive normalization per extraction. The radial test passes if

$$
\chi^2_{\rm radial}=\frac{(Y_h-RY_l)^2}{\sigma_h^2+R^2\sigma_l^2-2R\rho\sigma_h\sigma_l}\le9.
$$

This is a retrospective budget, conditional on the tracer models, fiducial templates, reconstruction and effective-redshift approximations. We use ρ=0 following [Alam et al., §III around Eq. 23](https://arxiv.org/pdf/2007.08991v2). Their expected small correlation in overlapping samples does not bound all shared systematics. The [four-coordinate scores](results/eboss.csv) include transverse distances and the within-tracer covariance. [Data import](dr16.py) averages a rounding asymmetry below 10⁻¹⁶ in the BAO-only covariance. These alternative reductions share objects. They overlap the DESI volume and are never added to each other or to the DESI test.

|What is fixed|Pass or attainable|Conflict|Meaning|
|---|---:|---:|---|
|Both training fits and both DR16 reductions|638|1,490|At least one point fails among the four comparisons for each conflict.|
|Same test restricted to 177 that passed both Plumb panels|112|65|All 65 can return inside the budgets by refitting.|
|Whole allowed parameter set, both reductions at ρ=0|1,680|448|Each attainable family has a witness for the two radial budgets. This says nothing about its training quality.|
|One or both reductions fail for every ρ in [−1,1]| |317|263 of these fail both even at maximum variance.|

[8,512 Plumb comparisons](results/dr16_audits.csv) · [measurement bridge and refusal controls](dr16/selected/radial.plumb) · [refitted witnesses](results/eboss_recovery.csv) · [3,942 replayed comparisons of changed points](results/dr16_recovered.csv).

For `p1_148` the shifted, no-BAO fit predicts 0.57761 against 0.66921 and 0.68618. This misses by 3.35 and 3.32 quoted widths at ρ=0. The first falls to three widths at ρ=−0.281 and to 2.45 at −1. With the original covariance, [hitting each centre separately](results/eboss_refits.csv) costs 2.21 and 2.97 in training χ². To enter **both** acceptance intervals costs just 0.034. Of the 65 point failures above, 62 move inside for at most one unit each. The largest required by the witnesses is 3.395. These are constructive upper bounds on the minimum cost.

[Refit code](recovery.py) intersects the two intervals, approximately [0.58766848, 0.75848653]. Multiplying by positive denominators, or taking powers for positive roots, gives affine coefficient inequalities for both search menus. Check the best box corner for feasibility. For a refit use a small interior margin, clip floating-point excursions back to the box and rescore, including the uncompressed likelihood. There are 1,389 already-inside fits and 1,971 new witnesses over the two calibrations.

[Interval checks in Plumb](boxes/exclusions.plumb) establish the sign of the affine expression over the entire box for 446 failures. The other two have fixed ratios (constant H and `selfpower`). The quadratic numerator minus nine times the variance is positive with outward derivative beyond endpoints rounded out to 10⁻⁸. Check all endpoints and their ordering. The broadest case replaces the variance by $(\sigma_h+R\sigma_l)^2$. [Failure list](results/box_failures.csv) · [454 checked claims](results/box_checks.csv) · [independent corner enumeration](test_transfer.py). At zero correlation 447 fail the full-shape reduction, 354 fail BAO-only and 353 fail both. The respective counts at maximum variance are 317, 263 and 263. All exclusions presuppose that the measurements transfer. A bad template can invalidate the test itself.

### Other measurements

* [Five disk masers](results/flows.csv) use the [Megamaser Cosmology Project](https://arxiv.org/abs/2001.09213) and [erratum](https://doi.org/10.3847/2041-8213/aec384), dropping NGC 4258, with the stated 250 km/s flow treatment. The frozen stretch point conflicts (χ²=62.51 vs 4.23 for ΛCDM). A [refit](results/disk_refits.csv) reaches the acceptance threshold for about 3.08 additional training χ². [Two lens time delays](results/lenses.csv) are conditional on the lens models, gravity and distance mapping. Stretch misses the HE0435 budget, 4.84 versus 3.841.
* [GW170817](siren.py) uses [strain-only samples](https://dcc.ligo.org/LIGO-P1800061/public), the [D² distance prior](https://arxiv.org/abs/1805.11579) and [group velocities](https://arxiv.org/abs/1710.05835). Under GR propagation, reweight by the host redshift likelihood times |dz/dD|/D², with common peculiar velocity treatment and normalized host density. The [relative low/high spin weights](results/siren.csv) for stretch are 0.088/0.087. They rise to 1.19/1.16 at a [closer refitted distance](results/siren_edges.csv). The shifted quintic is near unity. No detection-selection normalization or unconditional event evidence. The standard library's full strain-likelihood goal remains open.
* [Other marginal geometry comparisons](results/marginal_geometry.csv) retain the applicable covariance submatrices. BOSS, eBOSS and DESI share volumes, templates and sometimes targets. They cannot be accumulated as independent votes. [Plumb companion checks](results/companions.csv) keep these separate from the ranking.

## What the extra term predicts

Take the simplest representative of the four near-duplicates above. With $x=1+z$ and $E=H/H_0$ it is

$$
E^2=1+\alpha(x^3-1)+\beta\frac{z}{x}.
$$

|Fit|H₀ in km/s/Mpc|α|β|Legacy offset, mag|1.8–2.2 time in Myr|Matched ΛCDM time in Myr|
|---|---:|---:|---:|---:|---:|---:|
|Common|67.298|0.30173|0.23375|0|649.35|641.06|
|Offset|68.273|0.29838|0.07314|+0.02981|647.14|645.35|

### Does a new term beat a supernova offset?

[Fit just the supernovae](results/shape_profiles.csv). Freeze each inferred **shape**. For this comparison restrict α to the same [0.01, 0.95] as the nested control and β to [0, 50]. For the 15 clocks and, separately, six radial DESI coordinates, allow one positive amplitude per block. This removes both the H₀ and ruler normalizations. Use the full marginal covariance of each selected vector. [Plumb specification](curvature/test.plumb) · [30 comparisons](results/shape_native.csv). Reusing the radial rows alongside their parent vector is a refusal control.

|From supernovae only|α|β|Legacy mag|SN χ²|Clock χ²|Radial χ²|Clock + radial|
|---|---:|---:|---:|---:|---:|---:|---:|
|ΛCDM|0.3303|0|0|1631.42|6.12|10.92|17.03|
|Extra term|0.2768|0.3887|0|1629.82|6.72|6.88|13.60|
|ΛCDM with offset|0.3003|0|+0.03608|1626.50|6.28|5.87|12.15|
|Extra term with offset|0.3003|0|+0.03608|1626.50|6.28|5.87|12.15|

The middle two rows use equal numbers of continuous parameters. The offset gives a better prediction here. Both fit the external blocks within budget. Neither a physical calibration error nor a significant preference follows. These are development comparisons, assuming transferable reductions and independent blocks.

Clocks alone, radial distances alone and their combination all put β at the zero boundary. Including transverse and volume distances changes the clocks-plus-geometry optimum to β=0.2901. [Decomposition](results/compatibility.csv) separates improvements within the two datasets from the cost of forcing them to share one shape. With a single SN intercept, the gain is $1.600+1.484+(3.510-0.386)=6.208$. With a free offset it is $0+1.484+(0.014-1.199)=0.299$. Most of the original gain came from making the blocks agree and absorbing part of the supernova trend. With the offset, ΛCDM already aligns the blocks to 0.014 χ².

### A three-rate test with no absolute scale

For ordered redshifts choose $w=(x_2^3-x_1^3)/(x_3^3-x_1^3)$ and form

$$
D=1-(1-w)(H_1/H_2)^2-w(H_3/H_2)^2.
$$

This is related to the [Om3 diagnostic, Eq. 1.9](https://arxiv.org/pdf/1205.2870) with a normalization that stays finite at equal positive rates. A common multiplicative scale cancels. Use inverse ratios for $D_H/r_d$. For flat dust and Λ, D vanishes for every Ωₘ and any supernova shift. For the extension it equals $\beta [g_2-(1-w)g_1-wg_3]/E_2^2$ where $g=z/x$. This is positive for β>0 by strict concavity of $1-(x^3)^{-1/3}$ in $x^3$. Other changes to matter, geometry or the measurement process can also shift D.

[All 455 clock triples and 20 radial triples](results/triples.csv) have simultaneous outer intervals covering zero and both predictions. [Procedure](triples.py) projects each block's Gaussian 95% ellipsoid into two Fieller intervals using the block dimension, 15 or 6, and the pair covariances. It relaxes the joint region to a rectangle and imposes positive rates. A denominator compatible with zero can leave an unbounded side (blank lower endpoint in 13 cases). The DESI triple at (0.51, 0.934, 2.33) gives −0.05034 with outer range −0.21180 to +0.08584, against +0.00263 for the offset fit. The triples are heavily reused contrasts. Fit the original vectors once.

[At (0.1, 0.7, 1.5)](results/triple_design.csv), D is 0.01984 with a common zero point and 0.006432 with the offset. For a remaining bounded relative error e on each rate or inverse rate, $1-D$ changes by a factor in $[r^{-2},r^2]$, $r=(1+e)/(1-e)$. The two **fixed** prediction ranges are disjoint if $(1-D)r^4<1$. For the offset fit that gives e below **0.08066% per rate**. [Plumb](curvature/test.plumb) checks the cancellations and brackets the threshold. This sufficient total radius has no sigma interpretation. The offset profile already allows β=0 at Δχ²=1. A guaranteed separation of entire families is impossible here.

### A known pressure model and two physical completions

Assume spatially flat GR and assign the entire α term to separately conserved dust with Ωₘ=α. Neglect radiation on the late interval. In today's critical density units, with $a=1/x$, continuity gives

$$
\rho_X=1-\alpha+\beta(1-a),\qquad p_X=-\rho_X+\beta a/3.
$$

This is exactly [A. A. Sen's first-order pressure expansion, Eqs. 1–3](https://arxiv.org/pdf/0708.1072v2) with $p_0=1-\alpha-\beta/3$ and $p_1=-4\beta/3$. No novelty claim. At β=0 the extra component is vacuum. For β>0 a single adiabatic barotrope has $dp_X/d\rho_X=-4/3$. That completion has a short-scale gradient instability under the [perfect-fluid assumptions](https://arxiv.org/pdf/0811.2797v2).

A **separate** canonical scalar, with the [field notation below](#can-a-field-generate-the-quintic), has $U'=\sqrt{\beta a/F}$, $V=\rho_X-\beta a/6$, $3V_U/F=-7U'/2$ and $m^2/H^2=(7/2)(s-1/2)$. This specifies the potential on the fitted trajectory. [Eight Plumb checks](scalar/rolling.plumb) · [background](results/nested_field.csv) · [modes](results/nested_modes.csv) · [conditional quasar check](results/nested_quasar.csv). For the tested modes with k ≥ 0.01 h/Mpc the relative change in normalized growth rate from the smooth calculation is below 0.00038. With the offset, unit initial growth rate at z=2.5 and BOSS normalization, the smooth prediction for quasar $f\sigma_8$ shifts from 0.3706 to 0.3737. The reported coordinate is 0.462 with conditional width 0.0304 and additional normalization width about 0.021. The pulls including geometry conditioning are −2.47 and −2.36. Changing the initial rate from 0.5 to 1.5 spans 0.3315–0.3990 for the extension. The late background fixes neither those initial conditions nor the validity of the survey reduction. Growth remains open.

## How well can we time redshift two

Our [original 45 Myr radius](../forecast.csv) concerned two **SN-only** fitted families under particular intercept choices. With the wider data and a free legacy offset, [ΛCDM and the quintic](results/forecasts.csv) give 0.64535 and 0.65281 Gyr over 1.8–2.2. Their difference is **7.47 Myr**. Their profiles within 9 χ² of each optimum overlap extensively. No universal 45 Myr discriminator survives a change of question.

### Information in the existing observations

1. **Galaxy spectra.** The [JWST reduction](../chronometry/README.md) measures a change in the 4000 Å break. The four mass-matched pairs give 301–317 Myr of single-burst equivalent stellar ageing across three libraries. Adding an attenuation match gives 72–116 Myr. The [corresponding predictions](results/populations.csv) use the actual pairs' redshifts. The populations and spectroscopic calibration need independent control. Even in idealized injections, the four-pair scatter is 121–186 Myr.
2. **The existing high-z clock.** [Moresco 2015](https://arxiv.org/pdf/1503.01116), Fig. 2, §3 and Table 1, uses two weighted breaks and a population synthesis slope. H(1.965)=186.5±50.4 was already in ESR. [Reading the plot](../chronometry/older.csv) gives endpoints near 1.8253 and 2.0687. With the table redshift factor this corresponds to 0.430 Gyr (0.339–0.590 after transforming the reported endpoints). [Six full refits](results/finite_clock.csv) either omit it or replace its point prediction by K Δz / [(1+z_factor) Δt], using the plot or table factor and retaining the BC03 rate covariance. Frozen after omission, ΛCDM and the quintic predict 198.47 and 194.08 km/s/Mpc for the table-factor operator. Conditional residuals account for the other 14 clocks. No selection reversal. Neither conversion recovers exact redshift windows or the original galaxy likelihood.
3. **Candles.** [Two nearby endpoints](results/candles.csv) at 1.80119 and 2.26137, calibrated against 77 rows, give a transverse comoving distance difference 756 ± 591 Mpc (linearized), or 791 ± 605 under the alternative axis mapping. Under flat geometry Δt=(K/c)∫dD_M/(1+z). The [95% joint log-distance ellipse](results/candle_intervals.csv) allows essentially 0 to 2.63 Gyr for the target under the stated ordering. Two close redshifts do not ensure precise distance differences.
4. **Ordered clocks and rulers.** With a positive nondecreasing H, flat geometry and a common unknown ruler, [one clock and the surrounding BAO coordinates](results/analytical.csv) at their centres imply 0.612–0.785 Gyr. Including measurement uncertainty widens this to 0.337–2.248. Using [all eligible pairs](results/bracket_pairs.csv) gives the tighter, still wide [0.430–1.130 Gyr](results/brackets.csv), nominal conservative 95% under the stated compressed Gaussian model. These bounds treat the published rates as points. No assumption that the 15 clocks have independent errors.
5. **Refitting smooth forms.** Under a sufficient Bernstein-coefficient test for increasing H, [degree 12, p=1](results/ranges.csv) reaches 0.532 and 0.807 Gyr within 9 of its own minimum. Without BAO it reaches 0.375 and 1.072. These are attainable ranges from constrained searches. They need not exhaust all possibilities and carry no nominal coverage.

For the fourth check write B=c/r_d, v=B/H, ℓ=ln(3.2/2.8) and M the log-weighted mean of v on the target. Then Δt=Kℓ M/B. In [the construction](brackets.py), M is at least q=v(2.33). An upper bound averages [D_M(2.33)/r_d−D_M(c_i)/r_d−0.13q]/(2.2−c_i) at c_i=1.321,1.484. The uniform distribution from c_i to 2.2 weights earlier redshifts than the target log measure. Pair clock i with the nearest earlier radial ruler for the lower bound, later for the upper. D_V/(z r_d) also bounds v above on the earlier side. With b_j=1/(1+z_j), use X=mean(b_j H_i) and Y=mean(v_j/b_j) with the same positive normalized inverse-variance weights. Then XY≥B on the earlier side by Cauchy. On the later side XY≤Bη by the Kantorovich inequality, η=(max+min)²/(4 max min) over v_j/b_j. Take one-sided Gaussian bounds on X and Fieller bounds on the ruler ratios. Split tail probability 0.0125+0.0125 below and 0.01+0.01+0.005 above, reserving the last term for simultaneous bounds on η. No clock–ruler independence needed for this union bound. Choices were exploratory.

### Two obstructions to a more precise answer

**Exact blind direction under point sampling.** In the [gap](results/gaps.csv) add a smooth pulse of area 0.014 to r from 2.08 to 2.2 and subtract the same area from 2.2 to 2.26, or reverse both signs. All sampled rates and distance integrals stay fixed. [Durations](results/direction.csv) move from 0.641 to 0.577 or 0.705 Gyr. These extreme examples keep H positive but violate monotonicity. [Plumb](native/direction.plumb) checks the pulse identities and bounds. Real survey window functions could respond.

**A calibrated counterexample with a slope bound.** [Two explicit histories](results/alternatives.csv) in the `pp_ceph`, `fixed_cap`, 3.2, `b0_12_123456789abc` rows share H₀=72.76354, M=−19.25681 mag and A=30.13119. Each has 0 < d ln H/d ln x < 2 throughout the domain. They give **0.542348 and 0.634162 Gyr**. Their [costs](results/errors.csv) are 8.54 and 9.00 above the corresponding constrained optimum. The search found witnesses, with no assertion of extremality.

For fixed Gaussian covariances and independent blocks, the squared distance d² between their means is about 0.3635 for 1,375 light curves, 0.6504 for 15 clocks and 9.2261 for 13 ruler coordinates. The [external matrix check](certificate.py) bounds these by 0.5, 0.7 and 9.3 respectively, including both SN orderings. It verifies positive definiteness of C−δδᵀ/t for the respective ceilings t by subtracting a rounded Gram matrix and checking strict diagonal dominance with error bounds. [Plumb](resolution/resolution.plumb) checks polynomial identities, slopes via Bernstein subdivision, duration bounds and the final numerical inequality. The matrix arithmetic and statistical argument remain external.

With equal prior weights the optimal classifier error is Φ(−d/2)≈5.48%, provably above 5% even at d²=10.5. A method returning an estimate within ±45 Myr with at least 95% probability at **both** histories would classify them with at most 5% error by choosing the nearer duration. The two success regions are disjoint. Thus such **uniform** performance is impossible on this class for these Gaussian observations, even at fixed calibration. This is a frequentist limitation on a procedure. It does not rule out a narrower posterior under a stronger prior, real additional data, or high precision at selected points. [Search and sensitivity cases](distinguish.py) also include the simple absolute scale ambiguity when the intercept and ruler are free.

### What even noiseless sampling misses

How much of the uncertainty comes from **where we look**? Take each of the 383 passing fits in the two DES panels. Suppose we know that fit's predicted measurements exactly, including the absolute expansion and ruler scales. Keep the entire curve outside z = 1.484–2.33. DES-Dovekie ends at 1.14418. Inside this gap, the primary comparison has **one** stellar clock. DESI gives the rates at both boundaries and the distance across the gap, conditional on the ruler and template transfer. Allow a different positive, nondecreasing H *in the gap*. This replaces a finite equation menu with a continuous class of functions. It asks an identifiability question. No data are fit in this calculation.

For the common-intercept ΛCDM predictions, the following ranges for z = 2.2 to 1.8 survive **before** measurement error. The centre from the curve itself is 641.06 Myr. The two clock rows are alternatives. Both are idealizations of the same galaxies.

|Kept exactly in addition to the two DESI endpoints|Monotone only, Myr|Log slope 0–3, Myr|Log slope 0–2, Myr|
|---|---:|---:|---:|
|No clock inside|584.27–695.70|609.37–672.43|622.96–659.79|
|One rate at z = 1.965|595.27–678.72|618.18–663.56|628.70–655.21|
|Time between the two reconstructed bins|622.76–661.01|627.77–655.16|634.07–648.27|

[Monotone extrema](results/sampling.csv) · [slope restrictions](results/sampling_caps.csv) · [Plumb bounds](support/support.plumb). Ranges use the numerical outer endpoints from the finer calculation rounded to 0.01 Myr. They are neither confidence intervals nor lower bounds on the error of a particular estimator. Bounded slopes mean $0\le d\ln H/d\ln(1+z)\le s$ almost everywhere for an absolutely continuous log rate. No upper slope bound is implied by flat geometry.

**What survives changing the fitted equation?** In the monotone class, the number of time ranges wider than 90 Myr drops from 382/383 with no clock to 18/383 with a point rate and zero with the finite window. Median widths are 112.3, 83.9 and 39.6 Myr. At s = 2, nine sampled predictions cannot even reproduce the distance between the endpoints. Two more fail the rate or window constraint. At s = 3 one window fails. Each failure concerns **the fixed measurements predicted by that fit**, not the family after refitting. At s = 2 the widest remaining ranges are 40.4, 29.2 and 18.7 Myr. Preserving the actual redshift response can matter as much as adding a smoothness assumption.

**Two histories you can inspect.** Start from the common calibration point `p1_16`, which passes the three block budgets but costs 7.21 more χ² than the reference and predicts Lyα poorly when omitted. [The two explicit functions](interpolation/pair.plumb) share that exterior curve. Inside, mix 1% of it with 99% of a positive piecewise-linear inverse rate. Use three decreases of width 0.008 in redshift on each branch. The mass in each decrease fixes the integrated distance and the rate at the clock. Both H functions are continuous and strictly increasing. They give **609.99 and 701.00 Myr**. Every predicted entry of the 1,820 light curves, 15 point rates and 13 distance coordinates agrees between them, with the same parameters for all shared nuisances. The restriction to point sampling is essential.

* [Plumb](interpolation/proof/receipt.json) checks the shared area identity, positive masses, sampled values and separation above 91 Myr. It returns identical enclosures for the three costs, 7.30, 26.29 and 16.32, using the 22-bin SN block. The full light-curve equality follows from their redshifts. [Independent integration](results/sampling_pair.csv) gives one-sided log slopes of at least 100 and 84. These steep ramps would violate the caps. With the reconstructed window they yield **387.84 versus 441.20 Myr**, or 206.94 versus 181.91 km/s/Mpc with the table factor. Both are within the historical width.
* Under identical point operators and a noise law determined by their predictions, the distributions are equal. The two ±45 Myr success events are disjoint, so at least one has probability at most 1/2. Real redshift windows and the response of a fiducial BAO template to such rapid changes could break this equivalence. The receipt leaves stellar clock validity and template transfer open. The example is a counterexample to the information in a compression. It carries no evidence for such rapid evolution.

#### How the bounds are checked

Let $x=1+z$, $[l,h]=[2.484,3.33]$, $m=2.965$, $q=H_0/H$. Fix $q(l),q(h)$ and $J=\int_l^h q\,dx$. We seek $T=(1000K/H_0)\int_{2.8}^{3.2}q\,d\ln x$. For the clock, either constrain nothing, fix $q(m)$, or fix $F=\int_{u}^{v}q\,d\ln x$ for $u=2.825312159,v=3.068688133$. The last uses the reconstructed Moresco baseline in place of the point prediction with the **same** fitted curve. This substitution changes which mean we hold fixed. There is no gain in the number of observations.

1. **All monotone functions.** Write q as its final level plus a nonnegative distribution of downward steps of size $d\mu(t)$ at positions t. Total mass is $q(l)-q(h)$, first moment about l is $J-q(h)(h-l)$. The point fixes the mass to its left, allowing separate one-sided assignments at m. The window fixes the integral of $W_{uv}(t)=\ln[\max(u,\min(v,t))/u]$ against the mass after subtracting the final level. The objective uses $W_{2.8,3.2}$. [Nine linear combinations](results/sampling_envelopes.csv) of the available kernels dominate one or the other sign of the objective. On each piece, the derivative of the difference times x is affine. Plumb checks same-sign endpoints of this derivative and a nonnegative gap at both ends, with $10^{-11}$ rounding allowance on the intercept. [The code](sampling.py) finds a nonnegative step distribution attaining each numerical edge and checks the moment equations. Jumps can be read as limits of narrow transitions. For these data all required supports are found. A new unsupported case stops.
2. **Bounded slopes.** [The inner construction](sampling_caps.py) interpolates q in $x^{-s}$. Each segment is $a+b x^{-s}$ with both coefficients nonnegative by linear endpoint inequalities. Integrate both measures analytically. A linear program chooses the endpoint values, including every window boundary. For the independent upper check, multiply the desired integral by a sign and subtract the equality prices for J and F to obtain the weight $w=\alpha+\beta/x$. Introduce V with $V'=eV/x-w$, e = s when V is negative and zero otherwise. For actual slope $d=-xq'/q$ in [0,s], $(Vq)' + wq=(e-d)Vq/x\le0$. Integrate this inequality. Set the terminal value to the negative price on $q(h)$. On crossing m backwards, subtract the point price. The resulting bound is $V(l)q(l)$ plus the priced observations. Any choice of prices works. The code uses the grid solution for tightness and independently propagates V between zeros of w and V. Thus the upper check covers curves the chosen basis cannot express.
3. **Error accounting.** For s = 2 at the common ΛCDM point, [23 Plumb claims](support/proof/receipt.json) include both primitives, the six partitions, signs, jumps and outer limits. Within a cell $(V/x^e)'=-w/x^e$. Its sign is fixed up to $10^{-12}$ in w by checking the two ends. Over lengths below one, the endpoint and recurrence allowances put the wrong signed part of $V/x^e$ below $3\times10^{-12}$. Use $q\le1$, $x\le3.33$, $\ln(h/l)<1$, and at most 12 pieces. The $10^{-9}$ integral allowance covers the accumulated endpoints, signs and reference quadrature. For the latter the complex disk of radius 0.18 times the panel centre changes the cubic radicand by less than 0.65 in relative modulus. A geometric Taylor tail starting at degree 16 bounds composite GL8 with panel ratio below 0.095. The calculus, step representation and transport arguments are external. Other continuous bounds are numerical. At 128 subdivisions the largest inner-to-outer difference is 0.023 Myr, falling below 0.006 at 256, checking both signs on every feasible case. For infeasibility use the maximum area from $\min(q(l),q(h)(h/x)^s)$, the analogous point bound, or bound F itself without the clock constraint. No verdict comes from optimizer failure alone.


### What if the clock were perfect?

**A single time interval mainly fixes an absolute scale.** For each passed point, hold the shape $r=H_0/H$ fixed. Changing H₀ leaves the relative SN distances and the free BAO normalization available unchanged. It multiplies every predicted clock rate by the same factor. With $B=K\int_{1.8}^{2.2}r(z)\,dz/(1+z)$, an exact measured time T in Gyr would require $H_0=B/T$. In the correlated clock block write $v=W/r$ (apply the whitening matrix to the vector of inverse r values), $h_*=(v^TWy)/(v^Tv)$. The extra cost is

$$
\Delta\chi^2=(v^Tv)\left[(B/T-h_*)^2-(H_{0,\mathrm{fit}}-h_*)^2\right].
$$

[All 383 passing points](results/age_matches.csv) count the two calibrations separately. [Code](age_match.py) verifies that each selected equation has this scale symmetry and re-evaluates the uncompressed comparison. The original `cubic` and `doubleexp` controls couple shape and scale and do not enter this set. The constructive restriction here permits only H₀ to change. Any additional shape freedom could lower the cost further.

* If a new clock exactly returned the central time predicted by the candidate, ΛCDM could match it for at most 3.46 extra χ² on the common panel and 6.24 with the offset. In the opposite direction the largest costs are 4.33 and 8.51. To match the shifted square-root law, ΛCDM only needs H₀=68.478 instead of 68.669 and pays **0.00232**.
* [Intersecting the intervals](results/age_common.csv) with at most nine extra χ² per point gives 612.11–736.21 Myr common and 642.72–734.53 Myr offset. For the 177 equations that pass both, a time of 662.69 Myr costs at most 2.090 across the 354 fits. [Individual witnesses](results/age_witnesses.csv) retain all parameter changes.
* Take **680 Myr** as one illustrative value inside both ranges. Every one of the 383 fits can produce it with a cost below 3.55. [Plumb](matches/matches.plumb) checks all 383 durations with two GL8 panels (agreement within 10⁻⁵ Myr with the 32-node construction) and [re-evaluates the clock budgets](results/age_native.csv). An adaptive quadrature also checks all points. This is a counterfactual exercise with a freely varying absolute scale. **680 Myr is not a measurement.**

### Can existing absolute distances break that result?

Use the same five megamaser disks described [above](#other-measurements). For each host, predict $D_A=c I(z)/[H_0(1+z)]$ and $v=cz$. Require membership in each published marginal distance interval and a separate velocity cost $\sum_i(cz_i-v_i)^2/(\sigma_{v_i}^2+250^2)\le11.0705$ with speeds in km/s. Use one redshift witness per host throughout. Allowing all five peculiar velocities to move under this cost is an assumption. The distance intervals are 68% marginal posterior summaries from disk modelling, not hard physical limits or a joint likelihood. No 95% interpretation follows from this combination. NGC 4258 stays out. The absolute distances do not use the SN intercept or acoustic ruler. Velocity-frame, flow and sky correlations could still be shared. We keep the comparisons separate.

|Test per calibration|Common (180)|Offset (203)|
|---|---:|---:|
|Already within disk budgets before imposing a time|177|195|
|Can enter them by changing H₀ alone, with no target time|180|203|
|Can match 680 Myr and the disks by changing H₀ alone|8|53|
|Additional witnesses after changing shape and refitting, extra training χ² ≤ 9|143|123|
|Feasible point found only at greater training cost|5|6|
|No feasible point found by the numerical search|24|21|

The [disk profiles](results/age_disks.csv) also report the numerical boundaries in H₀ and T found for each frozen shape, with a scan for additional branches. [All points](results/age_disk_points.csv) · [Plumb decisions](results/age_disk_audits.csv) · [archived examples](masers/selected/witnesses.plumb). Before imposing a time, the 11 conflicts clear after adjusting H₀ for less than 0.70 in training χ² each. With the hypothetical time fixed, [the fit](age_disks.py) eliminates H₀ and searches over the original shape box and five velocity deviations, reprofiling the intercept, any allowed shift and the ruler amplitude. Retain each original Plumb budget separately and check the numerical velocity solution by a second distance inversion. Among the 266 extra successes, 247 have velocity cost above 11.070, right at the limit. They are examples of compatibility. The optimizer minimizes training cost subject to acceptance, so contact with that boundary is expected. Neither a large local cost nor a failed start proves exclusion.

The offset-fit **mixed cubic** keeps its original shape and matches the example for +0.475 training χ², with velocity cost 8.99. After shape refitting the square-root law costs +7.29 common or +2.78 offset. ΛCDM with the offset costs +2.49, with H₀=66.237, Ωₘ=0.28746 and a +0.04329 mag shift. Its common-calibration failure admits a stronger argument.

#### Why the common calibration matters

For **any duration ≥ 680 Myr** in flat dust plus Λ, with the compressed SN budget and the disk rule just specified, no common-intercept solution exists. The argument also works with a residual step of absolute size ≤0.005 mag. This small tolerance is a sensitivity example, without an independent prior. [Eight Plumb claims](limit/bound.plumb) · [generator](disk_bound.py) · [receipt](limit/proof/receipt.json). These claims verify the numerical bounds and algebraic ingredients. The ordering and likelihood arguments below are external.

1. For Ωₘ≤0.29, use the integer weights w in the Plumb file on the 22 redshift-ordered SN residuals, prediction minus data. Construct them by rounding the positive part of the upper cumulative sums of the precision-weighted residual at 0.29 after projecting out the intercept. Their sum is zero. All upper sums are nonnegative. Writing $S=(1+z)^3-1$, the Ωₘ derivative of the log distance is a positive-weight average of $-S/[2(1+\Omega_m S)]$ along the line of sight. It decreases with z. Summation by parts therefore gives the smallest weighted residual at 0.29. There it exceeds 29.74, including integration slack. The legacy weight is −288. With $w^TCw<29.12$, Cauchy gives $\chi^2\ge(29.74-288\times0.005)^2/29.12>27$. The projection of the exact decimal covariance is computed externally and checked against the full matrix.
2. For Ωₘ≥0.29, use $D_A\propto T I(z)/[(1+z)\int_{1.8}^{2.2}r(s)\,d\ln(1+s)]$. The same derivative ordering shows this distance increases with Ωₘ at disk redshifts. At 0.29 and 680 Myr the required H₀ is 65.9811. Even reducing the measured velocities by 2 and 2.75 total widths predicts 117.77 and 95.75 Mpc at NGC 5765b and CGCG 074-064, above their upper endpoints of 117.6 and 95.5. Distance increases with redshift over the entire allowed velocity region. Those two hosts alone require a cost greater than $2^2+2.75^2=11.5625$. The signs extend to Ωₘ=50 and also cover the nested label `p2_1`. These two common-intercept entries are the analytic failures among the 45 rows labelled `unresolved` by the numerical optimizer. The other 43 remain open, as do the 11 high-cost cases.

The critical assumption can be isolated. At Ωₘ=0.287 and exactly 680 Myr, even the common fit can satisfy the disks and pay only 7.29 extra in **uncompressed total** χ². Its **separate compressed** SN cost is 31.83, over 27. The [contrast rows](results/age_disk_points.csv) keep this failure. Removing the extra veto or freeing the offset changes the conclusion. This does not establish a physical preference for the extension.

### Would many precise ages help?

For the square-root fit, compare the **entire** proper-time curve with flat ΛCDM, allowing the latter to choose H₀, Ωₘ and a single unknown age origin. Write $T(z)=K\int_{z_0}^z r(s)\,d\ln(1+s)/H_0$. The [best uniform approximation](results/age_envelopes.csv) is extremely close. Each row below is a **different** ΛCDM fit. The cost is relative to the best ΛCDM in the corresponding full panel after reprofiling its nuisance parameters.

|Offset fit, z range|Interior redshifts|ΛCDM H₀|Ωₘ|Max age residual after centring|Max differential residual|Training cost|
|---|---|---:|---:|---:|---:|---:|
|0–2.5|0.216, 1.049|68.617|0.29895|2.974 Myr|5.949 Myr|0.008|
|0.1–2.3|0.312, 1.104|68.737|0.29730|1.816 Myr|3.632 Myr|0.015|
|1.8–2.2|1.887, 2.086|69.650|0.28700|337 years|674 years|2.148|

The last row is an approximation between mathematical curves, far below any claimed astrophysical accuracy. On 0–2.5 the common-fit analogue has maximum centred error 9.292 Myr. The interior redshifts plus the endpoints identify where *three consecutive durations* have the most leverage under equal deterministic errors. For the full offset range, an error radius ≥1.488 Myr on each absolute stellar age can already make the two curves indistinguishable by placing all measured values halfway between them. The corresponding radius for exact interval differences is 2.975 Myr. This concerns errors free to vary within bounds. Independent random errors can average down, an unknown formation history can destroy the interpretation entirely.

[Construction](age_shape.py) · [Plumb checks](envelopes/ages.plumb) · [54 claims](results/age_proof.csv). For two interior points $u,v$ in $x=1+z$, write $p=(H_0/H_{0,\Lambda})^2$ and $n=\Omega_{m,\Lambda}$. Choose p and n so that

$$
x(F_\Lambda-pF)=(n-p\alpha)(x-u)(x-v)
 [x^2+(u+v)x+u^2+uv+v^2].
$$

This exact factorization sets the sign of the derivative of the time residual. The two interior points and the endpoints therefore bound it on the whole interval. Choose u,v numerically so the three successive duration differences are nearly $+L,-L,+L$. A competing ΛCDM fit with all three differences smaller in absolute value than the smallest of these magnitudes would have to change its slope relative to the first ΛCDM fit in the same alternating pattern. The sign of the difference of the two time derivatives is the sign of an affine function of $x^3$. Two sign changes are impossible. Thus the best uniform error on differential times lies between the minimum absolute increment and the range of the residual. The error on individual ages after a constant shift is half as large. The nearly alternating values give both bounds to within 0.000002 Myr. This argument involves no derivative estimated from noisy galaxy ages.

**Numerical transport.** At real x≥1, in a complex disk of radius 0.18x, the fractional change of $F=1+\alpha(x^3-1)+\beta(1-1/x)$ is at most $1.18^3-1+0.24(0.18/0.82)<0.70$ for the checked curves. Use $F\ge1$ and $F\ge\alpha x^3$ at the centre. Thus the analytic integrands $1/\sqrt F$ and $1/(x\sqrt F)$ have modulus below 3. By Cauchy's coefficient estimate the degree-15 Taylor remainder at fraction q of this radius is at most $3q^{16}/(1-q)$. Twice this plus the rounded GL8 moment contribution bounds the error in a panel mean. The [standard rule](https://github.com/plumblang/plumb/blob/2c57ef832a1e5e8293961f5b892a61bb356e7b47/std/math/quadrature.plumb) has positive weights of total mass two and total moment defect below 10⁻²⁸. For the ten curve comparisons q≤5/32, giving less than 10⁻⁷ Myr per difference after multiplying by lengths and time scales. Plumb checks the GL8 values within 4×10⁻⁷ Myr of the alternating target. The disk proof uses q≤0.284, mean error below 2×10⁻⁸. At the pivot the mean inverse rate exceeds 0.5 on every SN segment and 0.25 in the high window, so the induced contrast error is below 0.001 and disk errors below 0.001 Mpc. The complex-analytic estimate and propagation of errors are external arguments.

**Test on published sampling.** [The age and transverse distance profiles](results/age_shapes.csv) use the actual four Wang bins per population, two selections of DESI stacks, and separately the six DESI transverse coordinates. Compare the full integrals at their reported representative redshifts. Use one constant per stellar population, no cut on an inferred point H, and a free positive scale. For transverse distances also give a weaker difference-only case with a free common origin. These are overlapping views, never combined. The column `distance` is the norm in whitened coordinates between the offset or common square-root prediction at its fitted scale and a nearby ΛCDM shape after refitting offsets, scale and Ωₘ. It is a measure of sensitivity under the assumed covariance, distinct from the observed χ². For the offset solution the distances are 0.000275 with eight resampled Wang ages, 0.000714 with 201 stacks, 0.06284 with six transverse coordinates or 0.01027 with only their differences. Even the last two rely on template transfer. Current precision is inadequate for this shape test.

### What measurement could help

* For those two fixed histories, [H(2)](results/clock_pair.csv) is 243.45 versus 205.77 km/s/Mpc. FLRW [redshift drift](https://doi.org/10.1007/s10686-024-09928-w), c Δt_obs [H₀−H(z)/(1+z)], gives **−2.57 versus +1.28 cm/s per decade** at z=2. A single Gaussian drift observation with σ below 1.17 cm/s per decade would separate these two simple hypotheses at less than 5% equal-prior error. Peculiar accelerations, wavelength stability and line variability would have to be controlled. [Darling's z=2.039 absorber](https://arxiv.org/pdf/1211.4585) has one epoch in Table 1. [ESPRESSO](https://arxiv.org/abs/2603.02318) probes a different redshift range with much larger uncertainties. No drift result is added to the fits.
* For the **shifted ΛCDM versus quintic** comparison, H(0.7)/H(1.5) is 0.63573 versus 0.65354. [Δχ²=1 profiles](results/forecasts.csv) give 0.63344–0.63805 versus 0.64297–0.66421. At Δχ²=9 they overlap. [DESI at 0.706 and 1.484](results/ratios.csv) gives 0.65879 with a one-unit profile of 0.63005–0.68792. [Removing both bins](results/pair_omissions.csv) and refitting is a development check. A new few-parts-per-thousand **absolute** ratio measurement with controlled sample evolution and redshift windows could challenge the central predictions independently of an SN zero point. The existing DESI points cannot serve again.
* For a curve-independent **duration** at ±45 Myr, suppose 0≤d ln H/d ln(1+z)≤s, an added assumption. For s=2 and H(2)=200, a total **radius** of 7.0 km/s/Mpc suffices. At s=3 this falls to 3.63 and at s=4 to 0.22. On the shorter Moresco baseline near the reconstructed centre, a total radius below 20.84 Myr suffices for s=2. [Design](results/clock_design.csv) · [current transported endpoints](results/clock_windows.csv) · [Plumb checks](leverage/window.plumb). These are error budgets, not standard deviations. A calibrated 95% interval in the input transports at that coverage conditional on the shape restriction and a valid age bridge.

To see the last result use u=ln(1+z) and g=1/H. The pointwise envelopes follow by integrating −s≤d ln g/du≤0 to the left and right. For an interior baseline of log-width w, let L,R be the unobserved log spans and y=g(end)/g(start)=exp(−s t) with 0≤t≤w. Normalize g(start)=1. Fastest decline for t then constant minimizes the measured area at m=(1−y)/s+y(w−t). Constant then decline maximizes it at M=(1−y)/s+w−t. The full-to-measured duration ratio therefore lies between the minimum over t of 1+[L+y(1−exp(−sR))/s]/M and the maximum of 1+[(exp(sL)−1)/s+yR]/m. These bounds are attainable in the piecewise-smooth class. [Independent quadrature tests](test_leverage.py) integrate the extremizers. At s=2 the multipliers for the historical window are 1.56362–1.61862. Even with that cap the current transformed endpoints span about 0.530–0.955 Gyr. Without a slope cap the unmeasured earlier segment can take arbitrarily long for a nondecreasing H alone.

## Which clocks measure the same thing

### A traceable catalogue, with explicit exclusions

We checked every row in [MNRAS 551, stag1607, Table 2](https://academic.oup.com/mnras/article/551/4/stag1607/8771483). The [numeric transcription](coverage/rates.csv) has 38 rows in paper order. Matching by citation and order gives the original 32 with the same central values and quoted widths, though six redshift labels changed, plus Wang (4), Loubser (17,22,27), Jiao (26) and Tomasetti (32), counting from one. The [additional numeric inputs](coverage/additions.csv) are from primary papers. The point tests freeze the `des` fits. Most of these data were used in the original fits.

[Plumb records](results/cc_review.csv) include one budget per rate, χ²≤9 in units of the published width, plus five explicit primary-source checks per history. [Individual rows for nine controls and examples](results/cc_selected.csv) give the externally minimized cost and Plumb's enclosing limits. The global scope cannot be completed because of shared lineage. Use **only individual findings**. No joint p-value, count of independent measurements or additional likelihood. Even a marginal pass requires that the stellar clocks transfer as evaluations at their effective z. The direct slope and population checks below challenge that premise.

|Case|Provenance|Handling|
|---|---|---|
|a|[Borghi et al. Eq. 2](https://arxiv.org/abs/2110.04304)|140 LEGA-C galaxies, Lick indices, 98.8±33.6 at 0.75. Same datum as row 24.|
|b|[Jiao et al. pp. 16–17](https://arxiv.org/pdf/2205.05701v3)|350 galaxies, overlapping LEGA-C parent, 113.1±15.1 statistical and −11.3/+29.1 systematic at 0.8. Keep row 26's symmetric 25.22 separately. For the sensitivity box only, 113.1+[−11.3,+29.1] = 122±20.2. A systematics-limited flag uses the box centre, not the primary nominal value.|
|c|[Jimenez et al. §2 and Eq. 3.2](https://arxiv.org/pdf/2306.11425v1)|Photometry, 105±7.9 statistical ±7.3 systematic at 0.75. Training uses the 140 galaxies in (a). Requires an approximately linear age relation on 0.65–0.85.|
|d|[SALT BCGs Eq. 6](https://arxiv.org/pdf/2506.03836v1)|53 objects, 72.1±33.9 statistical ±7.3 systematic at 0.5. Exclude the derived H₀ with a Planck+BAO prior.|
|e|[VANDELS](https://arxiv.org/pdf/2305.16387v1)|135±65 at 1.26. Same objects as the original pilot age bins and same summary as row 32.|
|External only|[MUSE clusters](https://arxiv.org/pdf/2512.02109v1)|66, statistical −29/+81, systematic ±13 at 0.542. Report distance in directional widths with and without one systematic excursion. No symmetric Gaussian replacement, no Plumb verdict. Shares a cluster with Refsdal time-delay work.|

For the sensitivity checks, profile one published systematic excursion as a deterministic allowance. This is a proposed range, not evidence the error is bounded. [Two refusal fixtures](results/cc_dependence.csv) show what happens when the spectroscopic analyses or the photometric training data are treated as independent. Grouping by parent is conservative. Lack of a recorded link does not establish disjointness. The [GAMA candidate catalogue](https://arxiv.org/abs/2609.12711) is a potential sample for further work, with no H value used here.

### A headline rate hides a consistency test

[Wang, Lei & Fan](https://arxiv.org/pdf/2601.07345v2), Figs. 4–5 and Table 2, provide an unusually useful check. [Reconstruct](wang.py) 3,429 vector markers in four panels. Verify redshift and colour alignment, split above the median log mass, recover all eight bin counts and reproduce Fig. 5's mean redshifts, median ages and absolute deviations divided by √n. Marker indices are plot order. There are no recovered DESI target IDs, selection likelihood or posterior chains. No spectral refit. The [reported four-pair estimator](results/wang_pairs.csv) uses g=K Δz/(1+z_mid), H_i=g_i/Δt_i, with propagated weights proportional to Δt_i⁴/(g_i²σ²_Δt). The four rates are 66.13, 63.62, 80.08 and 117.48. The last has just 7.5% of the weight. Pooling gives **71.326±3.450 statistical**, consistent with 71.33±4.20 including systematics in the paper.

* [4,096 galaxy resamples](results/wang_bootstrap.csv) give standard deviations 7.65 within bins or 7.80 repeating the mass and redshift cuts. This is sampling scatter of the plotted estimator. It omits stellar calibration and correlated survey errors. These estimates do not replace the authors' quoted errors.
* **A common expansion must time both mass groups.** Let L_i and H_i now denote *ages* in the low- and high-mass groups. Their second pairs give 1.117 and 0.586 Gyr. Allow an arbitrary constant formation time per group. For increasing H, time per log-redshift interval decreases. Since z_H1 < z_L2 < z_H2 < z_L4 < z_H4, the difference (L₂−L₄)−(H₂−H₄) cannot exceed f(H₁−H₂), where f=ln(x_H2/x_L2)/ln(x_H2/x_H1)=0.221353. The observed excess is 0.45549 Gyr. [Plumb](population/identity.plumb) rounds f up to 0.222 and checks the interval ratio, offset cancellation and algebra. The order premise and representativeness of the means are assumptions.
* [The profiled minimum](results/wang_cone.csv) over **all** nondecreasing positive H in the closure is 24.44 for the eight ages on the paper's diagonal error formula. Write proper time against log redshift as a constant plus nonnegative sums of descending hinges with knots at the observed redshifts. This spans decreasing convex nodal times. Project out the two offsets, solve nonnegative least squares, check dual feasibility and complementary slackness. With only positive H the minimum falls to 2.38. Keeping monotonicity but changing just the errors gives 7.18 using within-bin sampling or 6.53 using the reselected covariance. The χ²₆ tail in the output is an upper reference for a fixed true shape with two offsets under known Gaussian errors. It is not a calibrated test after selecting this contrast or estimating the covariance.
* The [frozen curves](results/wang_predictions.csv) tell the same cautionary story. ΛCDM predicts H(0.12)=72.43, close to the headline. Its eight-age χ² after profiling the two offsets is 51.79, or 20.50 with the reselected covariance. [The single Plumb contrast](results/wang_audits.csv) goes from χ²=22.21 to 6.12. All eight example points conflict for the tighter contrast and pass for the wider one. The necessary inequality alone gives 17.39 and 4.79. For the tight test, an extra +0.5 Gyr formation contrast is a verified ΛCDM witness. Removing the clock bridge leaves no verdict. Pooling both noise models is refused.
* With [two common redshift windows](results/wang_balance.csv), [matching](results/wang_matches.csv) mass and dispersion colour rank leaves 307 low-mass and 481 high-mass pairs. Their mean elapsed times differ by +0.368±0.206 Gyr, whereas the [ΛCDM redshift difference](results/wang_transport.csv) predicts −0.032. Matching metallicity and star-formation timescale too leaves 265+348 and a gap of −0.035±0.121. Both matched means are then short (0.594, 0.628 versus 0.902, 0.934 Gyr). Variables from the same spectral fit can induce selection bias. Neither cut validates a clock.
* In [4,096 synchronized simulations](results/wang_injection.csv) with a fixed redshift-independent distribution of formation residuals per mass group and H(0.12)=72.434, the weighted reciprocal estimator averages 69.446. Fixed reference weights give 75.256. Fitting the age scale first gives 72.958. On the data these estimators give 71.33, 89.13 and 83.31. Another clock definition, formed-mass weighted age under a delayed exponential with no mass loss, gives 85.35 when plugging in marginal parameters. These are sensitivity checks. None is proposed as a corrected observation.

### DESI ages behind other published curves

[Álvarez et al.](https://arxiv.org/abs/2608.13178) provide [galaxy memberships, ages and a chain](https://github.com/caalvarez1999/DESI-DR1-LRGs/tree/b380d40ad6da8900be94e2c7f3aec174f431eb01). [Pin list](tmj.csv) · [reduction](stacks.py). The reference mapping has 394 stacks and 323,021 distinct targets. Applying the released selection gives [201 stacks, 214,932 galaxies](results/stack_selection.csv). With the supplied age widths and median pivot z=0.57181, the [recomputed log likelihood](results/stack_replay.csv) differs by as much as 113.13 from 238,480 archived samples. [Omitting just stack 320355/54](results/stack_omissions.csv), 3,200 galaxies at z=0.808525, gives agreement to 2.3×10⁻¹². The public cut does not explain this omission. Both selections remain. The [standalone and zipped curves](results/stack_products.csv) also differ at 0.57 (96.42 versus 3.63), with covariance rank 4 for 45 coordinates. Do not invert that as 45 independent rates.

Direct [group contrasts](results/stack_contrasts.csv) near 0.55 and 0.70 give 0.983±0.145 Gyr on the baseline (36+18 stacks). Our seven predictions range from 0.911 to 0.946. The [Plumb check](results/companions.csv) refuses the common weight column shared by data and predictions. [Equal weights](results/balanced.csv) are a separate case (1.041±0.184), retained alongside the refusal. Replacing the entire clock and BAO blocks with the individual stack ages and five free group offsets gives [H₀=66.89 for ΛCDM](results/stack_search.csv), or 67.20 on the 200-stack reconstruction. One extra common formation trend takes it to 50.11 for only 0.14 lower χ². The direction of this change illustrates the lost age-scale information.

For [Loubser](https://arxiv.org/pdf/2511.02730v1), [Fig. 5](results/figure5.csv) yields 70 points and 53 retained markers. The [unweighted continuous broken line](results/slopes.csv) at 0.55 and 0.78 reproduces slopes −0.462, −0.299, −0.301 and reduced χ²=1.846. The first plotted slope, unlike −0.426 in the text, recovers the published H. The simple propagated slope error 0.0128 does not recover 0.003. The primary 119.45 at 0.67 appears as 119.46 in the 38-row table. [Fixed-clip response](results/bin_response.csv) remains conditional. Shared DESI targets, stellar models and data-dependent selection preclude treating these different analyses as independent confirmation.

## Can a field generate the quintic

No family cleared the development selection rule. We nevertheless used the best penalized higher-dimensional common fit as a **stress test for a physical completion**. These are additional models. The kinematic ranking receives no credit from them.

Assume flat GR, separately conserved pressureless matter, negligible radiation and no other components on this late interval. Put F=E². The Friedmann and acceleration equations give, in units of today's critical energy density,

$$
\rho_X=F-\Omega_m x^3,\quad p_X=xF_x/3-F,\quad
\rho_X+p_X=xF_x/3-\Omega_m x^3 .
$$

A real minimally coupled canonical scalar has nonnegative kinetic energy, requiring the last expression ≥0. Positive density is another test. [Frozen points](results/physics.csv) · [sufficient constrained refits](results/restricted.csv) · [Plumb identities and witnesses](native/physics.plumb).

* Only 112 of the first 1,608 primary points meet the numerical density and kinetic screen at Ωₘ=0.30. The degree-12 raw winner has negative enthalpy already at z=0. For the quintic the maximal allowed matter fraction is about 0.25750. At 0.30 the first negative kinetic term occurs near 0.1015. This rejects a specified completion at a point.
* At 0.25 the original quintic allows a rolling field. At 0.30 a different quintic with positive kinetic energy throughout costs **+0.508** χ² and gives Δt=0.65212 Gyr. At 0.35 the restriction is much more costly. These are sufficient constructions. A feasible fit demonstrates existence, an expensive local fit cannot prove exclusion.
* Write N=ln a, primes for d/dN, M=Ωₘ exp(−3N), U=φ/M_Pl with reduced Planck mass, P=−F′/3−M. For P>0 choose U′=√(3P/F) and V=F+F′/6−M/2. This fixes [the potential along the rolling trajectory](results/field.csv) up to a field origin and sign. No freely fitted V(z), continuation outside the interval, or independent derivation of initial conditions.

For pressureless comoving matter in synchronous gauge, define s=−F′/(2F), g=3V_U/F, m²/H²=3V_UU/F. [Integration](growth.py) uses [linear scalar perturbations](https://arxiv.org/pdf/astro-ph/0206372) in the convention

$$
D''+(2-s)D'=\tfrac32(M/F)D+2U'\delta U'-g\delta U,\qquad
\delta U''+(3-s)\delta U'+[(kc/(aH))^2+m^2/H^2]\delta U=U'D'.
$$

Set D=1, D′=0.5, 1 or 1.5 and both field perturbation coordinates to zero at z=2.5. The code's k=0 denotes a separate smooth approximation. At k=0.01–0.2 h/Mpc the normalized growth-rate difference from smooth is below 0.004 for unit initial rate. The [long-wavelength calculation](results/perturbations.csv) is a warning. The 0.30 fit reaches m²/H² near −24,800 around 0.165. At k=0.001 h/Mpc with unit initial rate the growing solution [reverses](results/reversal.csv) near 0.119. Moving 10% along the coefficient path toward the convex solution removes that reversal in the three tested initial conditions for +0.255 χ². A separate [nonnegative potential curvature requirement](results/convex.csv) at 0.30 costs +9.83 relative to the kinetic-only refit and loses the raw advantage over ΛCDM. Convexity is a stronger optional premise. Negative curvature alone does not prove an instability, and moving coefficients is a new fit.

With scale-independent smooth growth, fit one amplitude to BOSS DR12's full geometry and growth block. Carry the fitted geometry and normalization to [eBOSS quasars](results/quasar.csv), including the within-block conditional shift and amplitude variance, assuming zero inter-block covariance. At unit initial rate the pulls for ΛCDM and scalars 0.25/0.30 are −2.55, −1.01 and −1.84. Varying just the initial rate moves ΛCDM from −3.82 to −1.83. [Plumb](results/growth_native.csv) also records the full-block tests, a missing template premise and a shared CMASS refusal. Survey templates, early initial conditions and the scale-dependent response have not been validated. **No observational growth verdict on the background equations.**

## What Plumb checked

[Discovery](inventory.py) scanned the pinned standard library, 277 modules with 542 observations and 198 rules. [21 cosmology scopes and four theory queries](results/inventory.csv) give [36 distinct candidate observations](results/routes.csv), with required roles, conditions, overlaps and sources. These counts measure library coverage, not the entire published literature. Discovery itself evaluates nothing. [Explicit scope gaps](results/open.csv) are distinct from a candidate missing a required prediction.

* Same [Plumb scope](native/panel.plumb) for all 2,128 primary points, in the order clocks (15 coordinates, χ²≤25), compressed SN shape (22, ≤27), conditional DESI geometry (13, ≤25). [1,608 outcomes](results/menu_audits.csv) give 82 consistent, 587 first conflicts on clocks, 869 on SN and 70 on BAO. [520 more](results/monotone_audits.csv) give 98 consistent and 422 first SN conflicts. **180 point passes** under those budgets. Fits used those data. [Repeating with the offset](results/offset_audits.csv) gives 203 point passes and 589, 1,219, 117 first conflicts respectively. **177 pass both** calibrations. The designation is conditional, and a failed point need not condemn a family.
* The enlarged [clock review](results/cc_review.csv) gives **888 histories with individual conflicts and 1,240 incomplete** because the catalogue cannot be pooled. Across 91,504 separate checks there are 86,097 comparisons within budget, 249 systematics-limited results and 5,158 conflicts. All 180 primary passes clear all 43 checks considered separately. Their maximum discrepancy in the 38-row compilation is 2.061 quoted widths. This adds no discriminator for that set. The MUSE directional comparison is additional and external.
* The full likelihood determines rankings. The compressed Plumb comparison is a second test with different observables. Across the first menu, 1,066 models differ by over one in **relative** SN χ² between these treatments. The native formula matches an independent evaluation of the same compressed observable. The first quadrature trial failed the numerical tolerance for a steep root model. The final root bridge uses four panels of eight nodes after a cubic variable substitution. [Numerical checks](test_results.py) retain both the failure case and the accuracy test.
* [Prediction clustering](results/clusters.csv) groups the 82 first-menu passes into 40 groups at complete-linkage diameter one in the whitened prediction space. This is a scale choice. A stronger [constructive near-duplicate](results/imitation.csv) with p=1, n=12 approximates the shifted reference to relative error ≤8×10⁻⁸ on the entire domain, changing the duration by about 22 years. [Rational bounds](indistinguishable.py) use (r/r_Λ)²=q²[Ωₘ a+(1−Ωₘ)a⁴], a=1−5u/7. The price is +5.15 χ² versus that polynomial family's own best fit. A different label can encode indistinguishable predictions.
* [108 archived receipts](#reproduce) are split across [native](native/receipts/), [resolution](resolution/proof/), [finite baseline](leverage/proof/), [population](population/receipts/), [clock review](review/), [DR16](dr16/selected/), [refits](repaired/selected/), [family exclusions](boxes/), [scalar](scalar/), [three-rate checks](curvature/), [age envelopes](envelopes/), [matched ages](matches/), [disk refits](masers/selected/), [duration bound](limit/), [interpolation](interpolation/) and [sampling envelopes](support/). They include the [missing template control](native/receipts/missing/receipt.json), [constant-H conflict](native/receipts/des_constant/receipt.json), [reference](native/receipts/des_lcdm/receipt.json) and [duplicate observations](population/receipts/overlap/receipt.json). The three full 2,128-point sweeps and the large DR16 and disk comparisons are regenerated in scratch with per-case body hashes in the result tables. The Python fits, source extraction, simulations and external algebraic certificates are independently testable work. Plumb verifies the specified bridges, locked claims, premises and decisions. It cannot certify selection effects, unknown covariances or physical assumptions.

## Reproduce

Use this directory with the sibling [Plumb source](https://github.com/plumblang/plumb/tree/2c57ef832a1e5e8293961f5b892a61bb356e7b47) at `2c57ef832a1e5e8293961f5b892a61bb356e7b47` and its `std/lock.json` SHA-256 `24204d4e9d17e39ac924bb3a424870a46651a9617283088f66d5efd5ea558bea`. The [430 pinned files](results/inputs.csv) total 183,691,350 bytes. [Fetcher](fetch.py) verifies SHA-256 and reuses downloads. Also keep the sibling [JWST reduction](../chronometry/), [ESR sources](../inputs.py), [Pantheon axis alternative](../../pantheon_axes/) and the Hubble repository's projection scripts. For large arrays allow extra scratch space. The simulation stage alone refits both menus 1,024 times.

```sh
work=$(mktemp -d)
uv venv --python 3.12.12 "$work/env"
. "$work/env/bin/activate"
uv pip install -r requirements.txt
core=$(cd ../../../../plumb && pwd)
export PLUMB_STD="$core/std"
PLUMB="$core/target/release/plumb"
# If building locally use the pinned source
# (cd "$core" && cargo build --locked --release --bin plumb)

# Full generation and offline replay. Use a fresh destination.
JOBS=4 ./run.sh "$work/study" "$work/cache" "$PLUMB"
# After warming the caches, repeat verification without downloading.
STAGE=check ./run.sh "$work/study" "$work/cache" "$PLUMB" --offline
```

Alternatively run [the script](run.sh) with `STAGE=base`, then `simulations`, `audits`, `check` using the same arguments. Only the first stage needs network on a clean machine. The base stage produces the primary fits, reductions and small archives. The audits stage also emits and replays the large sweeps. Set `JOBS` to control concurrency. A check-only rerun uses the archived subset and the numerical tables. To replay the full chronometer sweep use `python clock_review.py --out "$work/study" --cache "$work/cache" --binary "$PLUMB" --scratch "$work/study/review" --jobs 4 --offline --replay`.

For all DR16 and disk comparisons use the following commands after generation.

```sh
python dr16_audit.py --out "$work/study" --cache "$work/cache" --binary "$PLUMB" --scratch "$work/study/dr16" --jobs 4 --offline --replay
python dr16_audit.py --out "$work/study" --cache "$work/cache" --binary "$PLUMB" --scratch "$work/study/repaired" --jobs 4 --offline --recovered --replay
python disk_audit.py --out "$work/study" --cache "$work/cache" --binary "$PLUMB" --scratch "$work/study/masers" --jobs 4 --offline --replay
```

For **the checked-in receipts**, replay requires the same executable, SHA-256 `4a1cd7d1ddf17fded8fd5fe740eef4dfc85514e1a58ed232aa5ddb89438ed824`. A build from the same commit may have different bytes. In that case generate into a new destination and compare numerical results and decisions, preserving the archive. With the original executable and warmed caches use

```sh
STAGE=check ./run.sh results "$work/cache" "$PLUMB" --offline
```

For an exact local comparison after replay, run the following from this directory.

```sh
python parity.py "$work/study"
```

I repeated the offline calculation in a second Python environment with a separately populated cache, including the later clock, disk and sampling stages run individually. All **197 CSV tables matched byte for byte**. All **108 archived Plumb receipts** matched both on body contents and on the recorded body SHA-256. [The comparison](parity.py) ignores changing attempt metadata and checks the archive subset of the fresh output. It complements Plumb replay, which validates the receipts themselves. The 65 regression tests passed on both sets. Cross-platform numerical identity is not assumed.

To generate the interactive comparison with the pinned Python environment, run `python explore.py "$work/expansion.html"` for the archived fits or add `--results "$work/study"` to use a fresh run. The chart recalculates H and the clock durations from the fitted coefficients. The sampling view contrasts a point rate with the finite time measurement across several slope assumptions. The exact-time slider shows the scale-only test with and without the disk intervals. Other parameters can change in the separate 680 Myr refits.

[Protocol](design.md) · [fits by panel](results/fits/) · [additional forms](results/roots/) · [fixed-point summaries](results/audits.csv) · [identities](results/proofs.csv) · [resolution claims](results/resolution.csv) · [clock design claims](results/window_proof.csv). The appropriate next experiment is to freeze a finite set of predictions, a calibration allowance obtained from disjoint objects, the redshift response and a loss rule before receiving a new observation. A larger unrestricted search on these same outcomes has low priority.
