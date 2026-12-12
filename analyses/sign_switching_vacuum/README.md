# Sign-switching vacuum

At the released World Cup fit to CMB, BAO and uncalibrated Pantheon+, the abrupt vacuum sign switch fits the published acoustic geometry. The absolute luminosity calibration gives a different result. The 77 Pantheon+ calibrator light curves and the retained Pantheon+ distance sample require disjoint ranges of absolute supernova magnitude at that cosmology. The DES-Dovekie distance shape also exceeds its budget slightly after its normalization is fitted independently. These conclusions concern one published cosmology. [World Cup II, §II.K and Tables XI–XII](https://arxiv.org/abs/2607.13283v1) · [Released fits and profiles](https://doi.org/10.5281/zenodo.21277319)

## Model and published point

Akarsu et al. replace a constant vacuum density by a positive amplitude times sgn(zₜ − z) in a spatially flat universe. The vacuum is positive today, zero at the switch and negative at higher redshift. The comoving distance and age integrate the two branches separately. At the published point, H rises from 348.211 to 357.622 km/s/Mpc as the universe crosses the switch towards the present. The distances remain continuous. Eq. (10) of World Cup II prints the sign in reverse order. The positive present-day branch reproduces the archive. This analysis covers the abrupt mirror model. The error-function, finite-width and curved cosmologies have separate expansion histories. [Akarsu et al., Eqs. (1)–(4), Table I](https://doi.org/10.1103/PhysRevD.104.123512) · [World Cup II, Eq. (10)](https://arxiv.org/abs/2607.13283v1) · [Smooth models](https://doi.org/10.1016/j.dark.2026.102351) · [Curvature extension](https://doi.org/10.1016/j.dark.2026.102423)

The witness takes one row from `SignSwitch/CMB_BAO_SNe/SignSwitch/baseline_BS_switch.bestfit` in the Zenodo archive. It gives H₀ = 68.82524 km/s/Mpc, ωb = 0.02238001, ωc = 0.1190285, zₜ = 3.447022, individual thermal neutrino mass 0.003143434 eV and Pantheon+ M = −19.39876 mag. The fit uses Planck PR4 CamSpec with Planck low-ℓ Commander TT and SROLL2 EE, ACT DR6 and SPT-3G primary spectra, ACT+Planck and SPT lensing, DESI DR2 BAO and relative Pantheon+ distances. The fit omitted the local absolute-distance calibration. The best-fit member has SHA-256 `1c1c624be1d4a0dc4221f833ee324368b175cd33735aed9cdbbf8d5d3facae6f`. A neighboring profile row at H₀ = 68.62524 and zₜ = 4.256151 agrees with the Fig. 1 marker at its plotting precision. The best-fit member has the lower archived profile χ². Table XII gives the marginalized H₀ = 68.49 ± 0.28 km/s/Mpc. [World Cup II, Fig. 1 and Table XII](https://arxiv.org/abs/2607.13283v1) · [SignSwitch.zip](https://zenodo.org/records/21277319/files/SignSwitch.zip?download=1)

The alternate `CMB_BAO_SNe_Mb/SignSwitch/baseline_BSM_switch.bestfit` adds a Gaussian SH0ES prior of −19.253 ± 0.027 mag. Its joint row gives (H₀, ωb, ωc, zₜ, mν, M) = (69.49459, 0.02240196, 0.1190168, 2.782456, 0.001063840 eV, −19.37874 mag). It supplies a second check of the background. The three-degenerate thermal approximation in the source gives input rest-mass sums of 9.43 and 3.19 meV. Interpreting those sums as physical masses of three active neutrinos puts each below the roughly 59 meV minimum inferred from normal-ordering oscillation splittings. The expansion audit imposes the source's cosmological prior. An oscillation-constrained fit of the switch would require an allowed spectrum. Earlier CMB+BAO fits report 68.82 ± 0.55 km/s/Mpc with pre-DESI BAO and 68.75 ± 0.33 with DESI DR2 geometric data. Those values are posterior marginals. [World Cup II, §V.D and Fig. 6](https://arxiv.org/abs/2607.13283v1) · [Akarsu et al., Table I](https://arxiv.org/abs/2108.09239v3) · [Ibarra-Uriondo and Bouhmadi-López, Table III](https://arxiv.org/abs/2602.12347v2) · [Released paired optimizer files](https://doi.org/10.5281/zenodo.21277319)

## Search domain and calculation

The World Cup run sampled H₀ ∈ [60, 80] km/s/Mpc, ωb ∈ [0.017, 0.027], ωc ∈ [0.09, 0.15], zₜ ∈ [1, 10] and three degenerate species with individual mass ∈ [0, 10] eV. The source thermal settings are Tν/Tγ = 0.71611 per massive species, Nᵤᵣ = 0.00441 and total N_eff = 3.044005. The candidate approximates their energy density by the square root of the sum of squared relativistic and rest-mass terms, using the CLASS rest-mass conversion 93.14 eV. Flat closure sets the vacuum amplitude. Where that amplitude would become negative today, the mass coordinate spans only the physical portion through zero vacuum. This reparameterization represents the domain without imposing a probability measure. It leaves the published mass unchanged at both points. The cold matter and baryons alone ensure expansion on the negative-vacuum side throughout that domain, since (1 + zₜ)³(ωb + ωc) is at least 8(0.09 + 0.017), which exceeds the maximum h² = 0.8². The spectrum parameters ln(10¹⁰Aₛ) ∈ [2.6, 3.5], nₛ ∈ [0.9, 1.1] and τ ∈ [0.004, 0.1] do not enter these background predictions. [World Cup II and archived log.param](https://doi.org/10.5281/zenodo.21277319) · [CLASS neutrino normalization](https://github.com/lesgourg/class_public/blob/3ad9caf3f9425cc7d6e17298e82c5b7b61f7bee3/source/input.c)

The candidate applies eight-point Gauss–Legendre quadrature in √a on each side of the switch. The separate reference uses upstream CLASS 3.4.4, its Fermi–Dirac neutrino integration, HyRec 2020 and the release's 2025 PRIMAT helium table. At fixed scale factor the standard species retain the same densities, so subtracting twice the present vacuum density from H² before the switch gives the switched expansion rate. Adaptive integration then gives the distance and age. Standard thermal endpoints suffice at the displayed precision. For z ≥ 1000 the change in H² between the two signs is at most 2(0.8)²/[(0.09 + 0.017)(1001)³] < 1.2 × 10⁻⁸ relative to the baryon-plus-CDM term alone. Perturbations through the jump, CMB lensing, the late ISW effect and the source's full spectral likelihood remain open. [CLASS revision used for the calculation](https://github.com/lesgourg/class_public/tree/3ad9caf3f9425cc7d6e17298e82c5b7b61f7bee3) · [Reference script](reference.py)

| Quantity | CMB + BAO + SN, reference / archive | With SH0ES prior, reference / archive |
|---|---:|---:|
| Drag ruler, Mpc | 147.359837 / 147.3598 | 147.338441 / 147.3384 |
| Age, Gyr | 13.724863 / 13.72486 | 13.685991 / 13.68599 |
| 100θ at maximum visibility | 1.0416278 / 1.041628 | 1.0416754 / 1.041675 |
| 100θ at CLASS optical depth unity | 1.0442958 / 1.044296 | 1.0442312 / 1.044231 |

At the uncalibrated point, the Plumb approximation yields r_d ≈ 147.354 Mpc, age ≈ 13.72494 Gyr and H(2.33) ≈ 235.821 km/s/Mpc. The CLASS reference gives 235.823 km/s/Mpc. The study's early CMB angle uses the CAMB decoupling convention. CAMB 1.6.5 at the paper's YHe gives z★ = 1089.8266 and r★ = 144.69156 Mpc. Using the switched distance gives 100θ★ = 1.040909, compared with 1.04087 in Plumb, a difference of about 0.16 of the compressed angular-scale standard deviation. Both angles in the table use the CLASS conventions. [Acoustic conventions and calibration](../../README.md#shared-conventions) · [DESI early-only compression, Appendix A](https://arxiv.org/abs/2503.14738v3)

## Scope and external observations

The primary calibration uses 77 Pantheon+ light curves with released Cepheid host distances. Their GLS projection gives M = −19.24888454 ± 0.03010569 mag. At the paper's M = −19.39876 mag its marginal χ² is 24.78357 against 9. The retained shape has marginal χ² = 32.91408 against 40. Allowing M to vary gives the calibrator interval [−19.3392016, −19.1585675] mag and the shape interval [−19.4096909, −19.3870155] mag. At the nearest magnitude permitted by the calibrators the shape alone costs χ² = 226.03. This calculation solves the two marginal budget inequalities with the same M. The 1,298 retained light curves exclude every flagged calibrator and flow CID, and overlap the uncalibrated fit's distance sample. [Pantheon+ calibrator and redshift-bin projections](../../scripts/r22_dependence.py) · [Retained sample](../../scripts/project_pantheon.py)

The same-release STAT+SYS covariance supplies the 1 × 20 cross-block between the calibrator magnitude and the retained shape bins. Using the full 21 × 21 matrix gives joint χ² = 56.40159 at the paper's M. Profiling a shared M over [−19.6, −19.1] mag gives 55.71426 at −19.3952720 mag. These are separate numerical likelihood diagnostics. The study applies the individual block budgets above. The cluster formation delay stays free in [0.2, 0.4] Gyr, with 0.3 Gyr in the witness. [Released host-distance and SN covariance](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR) · [Reference calculation](reference.py)

| Observation | Domain of the comparison |
|---|---|
| DESI DR2 BAO | The CLASS effective-redshift Gaussian gives χ² = 10.311502 at the paper point, consistent with the archived 10.31150. The Lyα forest includes absorption wavelengths 3600–5772 Å, corresponding to Lyα redshifts up to about 3.75. The jump lies within that support and changes the radial dilation by about 2.7% across the transition. The correlated BAO block requires a redshift-window response before a scope comparison can use it. |
| Early CMB and primordial abundances | At the paper point all three neutrinos are relativistic at decoupling. The early-only CMB reduction and Fields central-rate abundance response apply under the study's thermal assumptions. The paper used PRIMAT helium consistency. At the broad prior's high-mass end even the acoustic horizon changes, and the baryon domain extends beyond the local epoch and abundance checks. |
| Pantheon+, chronometers and age | At the paper point all retained SNe and chronometers are on the positive-vacuum side. The wider switch prior crosses both surveys' bins, leaving their compressed responses open. The cosmic age always integrates both branches, with the study's delay and stellar calibration. |
| DES-Dovekie | At the paper point the independent CLASS calculation gives a 22-bin distance-shape minimum χ² = 27.6685 against 27, after fitting a separate [−1, 1] mag offset (optimum ≈ −0.04897 mag). The Plumb companion certifies χ² ≥ 27.030 across the offset range, only 0.03 above the budget. The source fit excluded DES-Dovekie, which shares 223 literal CIDs with retained Pantheon+ and 116 with the flagged flow sample. The companion retains the separate R22 full-fit magnitude marginal, which gives χ² = 25.46914 at the paper's M. Its absolute magnitude and the Dovekie shape offset can vary independently. The shape threshold applies to these compressed bins. The wide prior can cross one of them. |
| H0DN, same-host distances and duality | The study's V00 extraction fixes q₀ = −0.55 and j₀ = 1. Its cosmography lacks a transfer check for this candidate. The same-host correction is zero for each local stellar indicator. Photon conservation gives zero propagation tilt, while the published duality reduction conditions on flat ΛCDM. |
| Growth and shear | A background step alone does not fix the perturbations, their matching or the growth normalization needed for ShapeFit and DES shear. |

Each sector can choose its own shared point. The numerical results above use the same-release calibrator and shape covariance. The prior box is incomplete. At the published point, the bounds on the common absolute magnitude are incompatible. Conditional on the calibrator cut, the retained-shape χ² is at least 223.689 against a budget of 40. [Prior box](receipts/primary_box/report.md) · [Paper point](receipts/primary_witness/report.md). The sector receipts give the [Dovekie](receipts/dovekie_at_claim/report.md), [H0DN](receipts/h0dn_at_claim/report.md), [same-host](receipts/same_host_at_claim/report.md), [duality](receipts/duality_at_claim/report.md) and [growth](receipts/growth_at_claim/report.md) results at the published cosmology. [DESI Lyα wavelength selection, §II.4](https://arxiv.org/html/2503.14739v1#S2.SS4) · [DESI DR2 covariance and early CMB reduction](https://arxiv.org/abs/2503.14738v3) · [DES-Dovekie](https://arxiv.org/abs/2511.07517v3) · [Study receipt index](../../triage_report.md)

To reproduce the reference checks, extract the chosen best-fit member from the archive and run the following with NumPy, SciPy, CAMB 1.6.5 and the indicated CLASS build.

```sh
python reference.py /path/to/class /path/to/baseline_BS_switch.bestfit --camb --std-data /path/to/plumb/std/data
```

## How much can the geometry change inside the Lyα window?

The [DESI DR2 Lyα analysis, §II](https://arxiv.org/html/2503.14739v1) uses observed wavelengths from 3,600 to 5,772 Å. The [two archived fits](https://zenodo.org/records/21277319) both put the transition above the effective redshift 2.33 but inside this range. The [continuous bounds](../../research/surrogate_errors/switch_window.plumb) compare each fit with a continuation of its own positive-vacuum branch, at fixed non-vacuum densities, through $z=3.75$.

| Fit | Transition $z_t$ | Maximum fractional increase in $D_H$ | Maximum fractional increase in $D_M$ |
|---|---:|---:|---:|
| CMB, BAO and SN | 3.447022 | < 2.7086% | < 0.2189% |
| Same data with the magnitude prior | 2.782456 | < 4.5670% | < 1.1784% |

Write $H_\pm^2/H_{100}^2=X(z)\pm V$ with $V>0$. Put $m=\omega_b+\omega_c$. Flatness and nonnegative radiation and neutrino terms imply $V\le h^2-m$ and $X(z)\ge m(1+z_t)^3$ for $z\ge z_t$. With $u=V/X$, the fractional increase in $D_H=c/H$ on the negative branch is

$$
\frac{D_H^-}{D_H^+}-1 = \sqrt{\frac{1+u}{1-u}}-1,
\qquad 0\le u\le\frac{h^2-m}{m(1+z_t)^3}.
$$

Below the switch the histories coincide. The transverse change integrates only the tail above $z_t$. Since $D_H^+$ is positive and nonincreasing, its mean on that tail is at most its mean from zero to $z$. The tail therefore contributes at most $(z-z_t)/z$ of the full positive-branch distance. Multiplying the radial bound by this fraction at $z=3.75$ gives the last column. Plumb verifies the bounds over these closed intervals with the density and tail-weight premises visible.

These are distance bounds. They omit changes to the sound horizon. Continuum fitting mixes separations and redshifts through the [survey distortion matrix, Eqs. (3)–(5)](https://arxiv.org/html/2503.14739v1#S3.SS1). Bounding the recovered BAO parameters still requires running the estimator on a model with the switch. The effective-redshift diagnostic stays outside the primary decision.

## Final scope receipts

| Scope run | Verdict |
|---|---|
| [primary_box](receipts/primary_box/report.md) | `incomplete` |
| [primary_witness](receipts/primary_witness/report.md) | `contradicted` |
| [growth](receipts/growth/report.md) | `incomplete` |
| [growth_at_claim](receipts/growth_at_claim/report.md) | `incomplete` |
| [dovekie](receipts/dovekie/report.md) | `incomplete` |
| [dovekie_at_claim](receipts/dovekie_at_claim/report.md) | `contradicted` |
| [h0dn](receipts/h0dn/report.md) | `incomplete` |
| [h0dn_at_claim](receipts/h0dn_at_claim/report.md) | `incomplete` |
| [same_host](receipts/same_host/report.md) | `unaffected` |
| [same_host_at_claim](receipts/same_host_at_claim/report.md) | `unaffected` |
| [duality](receipts/duality/report.md) | `incomplete` |
| [duality_at_claim](receipts/duality_at_claim/report.md) | `incomplete` |
