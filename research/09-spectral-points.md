# CMB spectra at three literature points

The later [Cold NEDE calculation](../analyses/cold_nede/README.md#act-spectra-at-the-archived-point) uses a separate TriggerCLASS build, recombination controls and a calibration bound. It does not enter the three paired comparisons below.

Solving the axion field and recombination at the printed Jhaveri cosmology gives a drag radius of 142.4994 Mpc and DESI DR2 χ² of 11.929. Jhaveri et al. report 142.51 Mpc and 11.9. Holding the 13 CLASS distances, observed vector and covariance fixed and inserting the fluid ruler of 140.7353 Mpc raises χ² to 43.867. The ruler approximation alone moves this comparison across the study's budget of 25. Both scores assume the published DESI template transfers to the proposed cosmology. Testing that premise requires a tracer-level analysis. [Jhaveri et al., Tables II–III](https://arxiv.org/abs/2604.08530v1) · [DESI DR2 distance vector and covariance](https://github.com/CobayaSampler/bao_data/tree/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2)

| Published cosmology | Drag radius (Mpc) | ACT DR6 TT/TE/EE | Planck Plik-lite TT/TE/EE | Commander TT | SimAll EE | Conditional DESI DR2 |
|---|---:|---:|---:|---:|---:|---:|
| Jhaveri EDE | 142.4994 | 161.450 | 591.377 | 21.635 | 397.642 | 11.929 |
| ACT signed free-streaming radiation | 149.6485 | 157.250 | 587.787 | 22.938 | 398.215 | 17.372 |
| ACT varying electron mass | 146.0602 | 159.304 | 587.954 | 22.406 | 396.611 | 10.381 |

Each CMB column is the release likelihood's −2 log likelihood with its own additive normalization. ACT uses its 135 foreground-marginalized bandpowers, their windows and covariance. Plik-lite uses all 613 released high-multipole bins. Both take lensed temperature and E-mode spectra, in ℓ(ℓ+1)Cℓ/(2π) in μK². Commander and SimAll use the temperature and E-mode spectra at ℓ = 2–29. ACT and full-range Plik share sky and multipoles, so evaluate the columns separately. Lensing of these spectra enters the predictions. A lensing-reconstruction likelihood would require another data release. [ACT DR6 likelihood](https://github.com/ACTCollaboration/DR6-ACT-lite/tree/880eacb40d66722eb1c32d7b5621e91662b4d808) · [Planck likelihood data](https://github.com/CobayaSampler/planck_native_data/releases/tag/v1) · [Cobaya likelihood implementations](https://github.com/CobayaSampler/cobaya/tree/v3.6.2/cobaya/likelihoods)

**Jhaveri EDE.** CLASS_EDE solves the scalar and its perturbations with index 3, one 0.06 eV massive neutrino, HyRec, the bundled BBN helium prescription, Table I precision settings and HMcode. Table II gives ln(10¹⁰ A_s) = 3.0716, n_s = 0.98393 and τ = 0.0611. We set the temperature and polarization calibration factors to one. The paper fits calibration parameters and combines differently cut ACT and Planck data with SPT, CMB lensing and BAO. Its CMB χ² of 999.3 uses that combination. [Jhaveri et al., §II and Tables I–III](https://arxiv.org/abs/2604.08530v1) · [CLASS_EDE source](https://github.com/mwt5345/class_ede/tree/5a131c91d657dd9a7c6364cc45b038710f8d0d97)

**ACT radiation.** CAMB 1.6.5 uses RECFAST and the released H₀, helium fraction, A_s, n_s and τ at the signed minimum. We fix A_ACT = A_Planck = 1.001939683 and P_ACT = 1.001371217. The ACT minimum used CAMB 1.5.0 with CosmoRec. Its archived ACT-lite contribution is 157.115 and its Commander contribution is 22.939. Its low-polarization likelihood uses Sroll2 and its BAO release is DESI Year 1. [ACT radiation minimum and configuration](https://lambda.gsfc.nasa.gov/data/act/chains/neff/p-actlite-l-b_neff_camb.tar.gz) · [CAMB release](https://github.com/cmbant/CAMB/tree/1.6.5)

**ACT varying mass.** CLASS uses the released extra arguments, including HMcode 2020, HyRec and the mass transition at z = 50. We condition on the archived helium fraction 0.245999584 and derive spectra at the released H₀, A_s, n_s and τ. Its Commander contribution is 22.405 in the archive. A_ACT = A_Planck = 1.001553803. We set P_ACT = 1 because the published ACT multifrequency fit used separate polarization calibrations. The ACT-lite column is a new evaluation of this point. [ACT mass minimum and configuration](https://lambda.gsfc.nasa.gov/data/act/chains/melec/p-actbase-l-b_melec_class.tar.gz) · [CLASS source](https://github.com/lesgourg/class_public/tree/3ad9caf3f9425cc7d6e17298e82c5b7b61f7bee3)

These are backend-evaluated point diagnostics. All three cosmologies were fitted using some of the same CMB data. The primary scope's CMB budget of 9 applies to its three-coordinate compression. Applying a pass or conflict criterion to spectra requires its own predeclared scope, observing assumptions and budget. The frozen primary still reports incomplete for the Jhaveri point and contradicted on the local scale for the two ACT points. All three mechanism boxes remain incomplete. [Primary receipts](../triage_report.md)

## Solver-matched flat ΛCDM controls

The reference takes all six ΛCDM coordinates from `p-actlite_lcdm_camb.minimum`. The joint minimum has ωb = 0.02249754018, ωc = 0.1191918509, H₀ = 67.67354479 km/s/Mpc, A_s = 2.123076565 × 10⁻⁹, n_s = 0.9711681806 and τ = 0.06013004225. The archive fitted ACT-lite, multipole-cut Planck Plik-lite, Commander and Sroll2. The joint minimum supplies one CMB-fit cosmology for every block evaluated here, including full-range Plik-lite, SimAll and the conditional DESI DR2 comparison. [LAMBDA P-ACT-lite ΛCDM chain and minimum](https://lambda.gsfc.nasa.gov/data/act/chains/lcdm/p-actlite_lcdm_camb.tar.gz)

Each candidate and its control use the same Boltzmann solver, recombination code, nonlinear lensing model, numerical precision settings and fixed calibration values. (The LAMBDA ΛCDM archive used CosmoRec; each matched control instead adopts its paired candidate's recombination code.) Jhaveri uses CLASS_EDE with HyRec and its HMcode implementation. The control disables scalar shooting and closes the flat background with Λ. Both use the bundled BBN helium prescription. The varying-mass pair uses CLASS with HyRec and HMcode 2020. The control fixes the mass ratio to one and takes YHe = 0.2459100771 from the ΛCDM archive, alongside its six cosmological coordinates. The radiation pair uses CAMB 1.6.5 with RECFAST and HMcode 2020 lensing, with the same archived ΛCDM helium fraction and the ACT baseline N_eff = 3.044 at the control. The CLASS controls retain the corresponding pair's standard radiation settings (N_ur = 2.0328 and 2.0308, respectively, with one 0.06 eV massive species in both). [ACT extended models, §III](https://arxiv.org/html/2503.14454v2#S3)

The end-to-end `all` replay reproduced all three published-point rows at the precision shown above. The differences below subtract the matched ΛCDM scores from the unrounded candidate scores.

| Matched pair | Score | Control drag radius (Mpc) | ACT DR6 | Planck Plik-lite | Commander | SimAll | Conditional DESI DR2 |
|---|---|---:|---:|---:|---:|---:|---:|
| Jhaveri EDE | ΛCDM | 147.170065 | 159.4123973 | 592.3514619 | 22.4988398 | 397.4571769 | 23.3561694 |
| Jhaveri EDE | Δχ² | — | 2.0372666 | −0.9740691 | −0.8640113 | 0.1845467 | −11.4271813 |
| ACT signed radiation | ΛCDM | 147.173067 | 158.0983072 | 587.6386865 | 22.2179747 | 397.4306509 | 23.3058749 |
| ACT signed radiation | Δχ² | — | −0.8483333 | 0.1484185 | 0.7199805 | 0.7842030 | −5.9336351 |
| ACT varying mass | ΛCDM | 147.178535 | 158.0395002 | 586.9110467 | 22.2937452 | 397.4445827 | 23.2201171 |
| ACT varying mass | Δχ² | — | 1.2649817 | 1.0429313 | 0.1120625 | −0.8337627 | −12.8388114 |

The auxiliary EDE fluid-ruler score is 43.8674292 against the same matched DESI control of 23.3561694, giving Δχ² = 20.5112598. Because the CMB-only P-ACT-lite ΛCDM control sits at DESI DR2 χ² = 23.220–23.356—about 11.7 above the BAO-inclusive study baseline (11.558714)—the negative DESI Δχ² entries (−11.43, −5.93, −12.84) reflect the control's CMB-only BAO pull rather than a BAO improvement over the study's ΛCDM control (and leave $B_{\rm DESI} = 25 - S_{\rm DESI}(\theta_\Lambda) \approx 1.64\text{--}1.78$, versus 13.44 against the BAO-inclusive baseline). Across the three matched controls at the same nominal ΛCDM cosmology, solver and calibration differences shift Plik-lite by up to 5.44 and ACT DR6 by up to 1.37, illustrating why matched-solver evaluation or an explicit inter-solver bound is required.

## Replacement cuts

For a registered likelihood block $j$, define $S_j=-2\log L_j$ and $\Delta_j(\theta)=S_j(\theta)-S_j(\theta_\Lambda)$. Evaluate both terms with identical data bytes, masks, likelihood implementation, normalization and nuisance policy. Match the Boltzmann solver, recombination code, nonlinear lensing model and accuracy settings, or propagate an explicit bound on the inter-solver score discrepancy into the difference enclosure. If nuisances are profiled, freeze their bounds and priors before looking at the candidates and apply that policy to both sides. Any nuisance shared between blocks takes one value at a common witness. Keep the coherent reference cosmology fixed across blocks, including those for which another ΛCDM point improves the score. The replacement cut is $\Delta_j\le B_j$, with $B_j$ fixed before scoring candidates. Equivalently the absolute score limit is $S_j(\theta_\Lambda)+B_j$. DESI already has absolute budget 25 conditional on transfer, hence $B_{\rm DESI}=25-S_{\rm DESI}(\theta_\Lambda)$ using the corresponding solver-matched control. The three-coordinate CMB limit of 9 supplies no spectral budget. Register the spectral block selections and budget using matched ΛCDM controls and the adopted rejection calibration, including any joint nuisance treatment, before applying a spectral cut.

With score enclosures $[L_c,U_c]$ and $[L_\Lambda,U_\Lambda]$, the conservative difference is $[L_c-U_\Lambda,U_c-L_\Lambda]$. A qualified point clears the cut when the upper endpoint is within budget and fails it when the lower endpoint exceeds the budget. A straddling interval is unresolved. A box clears the joint test only at a verified common witness and conflicts only when all admissible points are excluded. Missing domain or transfer coverage leaves that obligation uncovered. These differences do not inherit a Wilks distribution, especially at the EDE boundary $f_c=0$, where the transition coordinates become unidentified.

- **Planck.** Keep Commander TT and SimAll EE at ℓ = 2–29 separate from high-ℓ Plik-lite. PR3 Plik-lite and PR4 CamSpec share the Planck HFI sky. A scope using either spectral replacement must remove the correlated three-coordinate Gaussian as a whole, retaining its lineage for overlap checks. ACT plus full-range Plik-lite needs an explicit cross-covariance or a validated cut scheme. The separate ACT score and the full-range Plik-lite score cannot be summed as independent. The archived ACT fits use Sroll2 EE in place of SimAll. Model spectra include lensing smoothing. A scope claiming the lensing coverage of the CamSpec compression also needs the corresponding reconstruction likelihood and shared-sky treatment.
- **DESI.** The conditional vector uses the same 13 DR2 rows and covariance as the primary BAO block. It replaces that block for the comparison and shares tracers with DR1 fits and the DR1 growth companion. An article that optimized on DR1 or DR2 has shared input lineage here. DESI DR2 mock recovery must bound shifts in the full correlated vector from changes to the oscillatory template, broadband shape, reconstruction and the tracer/redshift-window response for the specific mechanism. Propagate this bound coherently as a vector of systematic shifts in the likelihood with the released covariance. The current drag-radius enclosures propagate the solver discrepancy through the distances only.
- **Published inputs.** The Jhaveri point uses overlapping Planck, ACT, SPT and DESI DR2 data. Both ACT points use overlapping Planck and ACT spectra, joint lensing and DESI Year 1. These fixed-point differences compare each published point to the solver-matched CMB reference on the stated releases. An independent test requires a qualified block outside the inputs used to select the point. [Fit inventories](../study.plumb)

## Parameter domains

| Mechanism | Domain in the study | Evidence and remaining coverage |
|---|---|---|
| Axion-like EDE | h ∈ [0.6, 0.8], ωb ∈ [0.0214, 0.0234], ωbc ∈ [0.13, 0.15], f_c ∈ [0, 0.3], log₁₀z_c ∈ [3, 4.3], θ_i ∈ [0.1, 3.1] rad, n = 3 | The Jhaveri point is inside the box. The source sampled an acoustic coordinate, while the base prior endpoints are unspecified. The separate Poulin point has ωbc = 0.15505 and lies outside. The fixed scalar calculation uses the visibility maximum, whereas Plumb's primary compression uses a last-scattering convention. The fluid proxy contains no response to θ_i and has a 1.24% drag discrepancy at Jhaveri. The retained BBN history assumes no direct coupling and negligible early scalar energy. Establish the scalar, angle convention and template transfer across the domain before using a box cut. |
| Signed free-streaming radiation | h ∈ [0.1, 1], ωb ∈ [0.017, 0.027], ωc ∈ [0.09, 0.15], N_eff ∈ [1, 5]. The additional-only branch uses N_eff ∈ [3.044, 5]. | The ACT minimum is in the signed box. CAMB's angular inversion restricts the source projection to 10 ≤ H₀ ≤ 100 km/s/Mpc and its sampled θ_MC ∈ [0.0103, 0.0105]. Holding the ACT densities and N_eff, CAMB 1.6.5 gives h = 0.63215 and 0.69808 at those endpoints. At (ωb, ωc, N_eff) = (0.017, 0.09, 5), h = 0.97553 at the lower angle and the upper angle has no root in that bracket. The rectangular study domain includes coordinates excluded by ACT's angle prior. The Fields abundance response assumes constant equivalent radiation from freeze-out and unmodified weak spectra. Post-BBN production requires standard or separately computed abundances and a specified transition. Self-interacting radiation requires separate perturbations. |
| Varying electron mass | h ∈ [0.6, 0.8], ωb ∈ [0.01, 0.034], ωc ∈ [0.04, 0.2], m_e/m_{e,0} ∈ [0.4, 1.6]. ACT sampled 100θ_s ∈ [1.025, 1.055] with derived H₀. | The ACT best fit lies inside the study box. The h interval is a study restriction on the coupled angular projection. At the ACT best fit's densities, projecting the angle endpoints with CLASS and the pinned helium table gives h ≈ 0.41051–0.49072 at q = 0.9, h ≈ 0.63906–0.74093 at q = 1.007901667, and h ≈ 0.86260–0.98544 at q = 1.1. CLASS uses θ_s at maximum visibility. The optical-depth-unity angle and the scaled proxy are different. The ACT replay uses standard BBN helium, changes the mass at recombination and uses today's mass below z = 50. A physical post-BBN history also places the onset after element production. A BBN-active change requires its own weak rates, thermodynamics and light-element yields. The pointwise drag check covers the ACT history at its archived densities and mass ratio. |

For the EDE fluid diagnostic, write $Q(a)=a^4H_{\rm base}^2(a)/H_{100}^2$ for the base history. Throughout the stated box $a_c>5\times10^{-5}$ and $Q(a_c)<4.3\times10^{-5}+0.151a_c+0.64a_c^4$, using the radiation and matter terms and bounding the massive-neutrino square root by the sum of its two nonnegative terms. At $a\le10^{-9}$ the base $Q$ exceeds $3.5\times 10^{-5}$. The envelope's $F(a)-F(1)$ is at most 2 and its amplitude denominator contains a factor at least 0.7. Consequently its energy fraction there is less than $2\times10^{-19}$ over the box. This bound applies to the fluid envelope at these early scale factors. The scalar source and the nuclear-rate response have separate validation domains. [Fluid definition](../analyses/early_dark_energy/candidate.plumb)

For all three mechanisms, apply each source's own acoustic-angle convention, solve for h at each retained set of physical coordinates, and intersect with the declared h range before reusing its projected prior. Establish the mapping where roots appear or disappear. A full-domain T3 claim also requires verified accuracy or a discrepancy enclosure for the spectral, lensing and BAO predictions, including the edges and separate physical branches, over the proposed domain. The enclosures require evidence across the domain. [Jhaveri Eq. (4)](https://arxiv.org/html/2604.08530v1) · [ACT chain configurations](https://lambda.gsfc.nasa.gov/product/act/act_dr6.02/act_dr6.02_chains_get.html) · [Seto & Toda BBN-active electron mass](https://arxiv.org/html/2206.13209v3)

## Signed radiation and matched ΛCDM in Plumb

At the ACT signed minimum, $N_{eff}=2.833508707$ and $H_0=66.86827166$ km/s/Mpc. The [matched flat control](../baseline/matched_lcdm_ruler.plumb) uses $N_{eff}=3.044$ and $H_0=67.67354479$ km/s/Mpc. For each of the two published cosmologies, the four receipts use one set of physical inputs. The ACT and Plik-lite comparisons hold the calibrations at the signed point on both sides. Each pair passes `plumb compare`. The table gives outward-rounded score bounds and their conservative difference, signed point minus control.

| Separate comparison | Signed χ² | Matched ΛCDM χ² | Δχ² | Fixed-point cut |
|---|---:|---:|---:|---:|
| Conditional DESI DR2 | [17.411, 17.593](boltzmann_points/receipts/signed_ruler/report.md) | [23.457, 23.682](boltzmann_points/receipts/matched_lcdm_ruler/report.md) | [−6.271, −5.864] | 25 |
| ACT DR6 + calibration | [157.094, 158.204](boltzmann_points/receipts/signed_act/report.md) | [157.940, 159.059](boltzmann_points/receipts/matched_lcdm_act/report.md) | [−1.965, 0.264] | 164.216 |
| Plik-lite + calibration | [588.332, 588.450](boltzmann_points/receipts/signed_plik/report.md) | [588.181, 588.298](boltzmann_points/receipts/matched_lcdm_plik/report.md) | [0.034, 0.268] | 672.755 |
| PR4 lensing alone | [8.614, 8.906](boltzmann_points/receipts/signed_lensing/report.md) | [8.331, 8.635](boltzmann_points/receipts/matched_lcdm_lensing/report.md) | [−0.020, 0.575] | 16.919 |

Both cosmologies clear all four cuts separately. ACT and PR4 lensing leave the ordering unresolved at this precision. Plik-lite scores the signed point slightly higher and conditional DESI scores it lower. ACT and Plik-lite use overlapping sky and share calibration information. They are alternatives here. Neither their sum nor the sign of a score difference gives a significance. The ACT point was fitted on overlapping data. Its low H₀ and the [local supernova conflict](09-surrogate-errors.md) remain consequential. The primary campaign and its open obligations are unchanged.

**Radiation convention.** CAMB 1.6.5 uses the archived helium fraction and one 0.06 eV massive species. The [Python interface](https://github.com/cmbant/CAMB/blob/53c1f1c0208f75223cf3da2b163187deb7310f42/camb/model.py#L693-L709) gives degeneracy 1.0146666666666666 and physical neutrino density 0.0006111246359988895 for the signed point, 0.000644866570625114 for the control. The executable receives that density, the degeneracy and the remaining massless radiation explicitly. The [ruler](../analyses/extra_radiation/signed_ruler.plumb) enters the fixed flat matter-plus-Λ distance formula once. At the Python drag radii, independent eight-node Gaussian quadrature with the released DESI mean and covariance gives 17.518855 and 23.518727. Full CAMB distances give 17.372240 and 23.305875. The difference comes from the late-distance approximation and is outside the ruler error model. Both comparisons assume transfer of the survey template.

**What the numerical checks establish.** The [ACT](../analyses/extra_radiation/signed_act.plumb) and [Plik-lite](../analyses/extra_radiation/signed_plik.plumb) receipts cover 17,250 and 6,413 multipoles per cosmology. The reference uses CAMB 1.6.5 in Python, with the log-sampling transition at ℓ = 6000. The [executable](https://github.com/cmbant/CAMB/blob/53c1f1c0208f75223cf3da2b163187deb7310f42/fortran/model.f90#L186) uses 5000. For every TT, TE and EE entry, the check converts the reference μK² to dimensionless power by dividing by 2,725,500². It subtracts half the last printed unit from the absolute difference and compares any positive remainder with the declared discrepancy.

| Survey | TT allowance | TE allowance | EE allowance | Largest residuals after rounding across both points (TT, TE, EE) |
|---|---:|---:|---:|---|
| ACT | 6e−16 | 3e−17 | 2e−17 | ≤ 4.983e−16, 1.966e−17, 1.382e−17 |
| Plik-lite | 2e−18 | 2e−19 | 1e−19 | ≤ 8.287e−19, 5.082e−20, 3.522e−20 |

The reference adds the appropriate calibration term once per separate comparison, $((A-1)/0.003)^2$ for ACT or $((A-1)/0.0025)^2$ for Plik-lite. It gives 157.668020 and 158.516330 for ACT, 588.389081 and 588.240667 for Plik-lite. All four values lie inside the receipts. These are pointwise checks against a second interface to the same numerical solver. Both runs use RECFAST. They leave the original CosmoRec fit, shared model error, the continuous prior and the survey-template transfer unverified.

### Standalone Planck PR4 lensing

The [lensing scope](../baseline/pr4_lensing.plumb) uses the [nine NPIPE GMV bands](https://github.com/carronj/planck_PR4_lensing/tree/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/data_pr4) and the covariance marginalized over primary CMB uncertainty. The fixed-point cut 16.919 is the 95th percentile of χ² with nine degrees of freedom, rounded to three decimals. The released estimator compares bands over $8 \le L \le 400$ and uses the linear response through $L=2500$. Both points supply dimensionless $[L(L+1)]^2 C_L^{\phi\phi}/(2\pi)$ directly. [Carron, Mirmelstein & Lewis (2022), Eq. (2.15)](https://arxiv.org/abs/2206.07773) describes the marginalization. Do not add this score to a primary CMB comparison. The fit itself uses overlapping lensing data.

Cobaya `CMBlikes` reads the pinned release windows, fiducial correction and covariance independently of Plumb's reduction. It gives χ² = 8.759370 and 8.482065. Every one of the 4,986 Python CAMB values lies within the corresponding executable print interval at the reference settings. A separate absolute allowance of $3 \times 10^{-11}$ per multipole covers the resolution checks below. Each bound propagates through the lensing response before evaluating the covariance.

### Sensitivity to CAMB resolution

The three numbers are CAMB's `lSampleBoost`, `AccuracyBoost` and `lAccuracyBoost`. Each cell lists χ² for the signed point followed by its matched control. Only the numerical settings change. The primary scores include their respective calibration terms.

| Boosts | PR4 lensing | ACT DR6 | Plik-lite |
|---|---:|---:|---:|
| 1, 1, 1.2 | 8.7594 / 8.4821 | 157.6680 / 158.5163 | 588.3891 / 588.2407 |
| 2, 1, 1.2 | 8.7567 / 8.4809 | 157.6991 / 158.5372 | 588.4103 / 588.2404 |
| 2, 1.5, 1.8 | 8.7477 / 8.4739 | 157.7273 / 158.4294 | 588.4534 / 587.8061 |
| 2, 2, 2 | 8.7500 / 8.4756 | 157.8006 / 158.5697 | 588.3776 / 587.7357 |

The largest lensing residual after print rounding was $2.954 \times 10^{-11}$ or less, at $L=8$ in the control. The script checks every lensing value and the released χ² against its receipt at all four settings. This finite scan cannot bound the exact Boltzmann solution or other cosmologies.

**All scores stay below their respective cuts.** Three Plik-lite scores leave their fixed-resolution intervals. At (2, 1.5, 1.8) the signed score rises to 588.4534 and the control falls to 587.8061. At (2, 2, 2) the control falls further to 587.7357. All ACT and lensing scores stay inside their intervals.

How many individual spectrum values leave their allowances at least once? The [resolution scan](../scripts/spectral_point.py) compares each value with its own archived centre. It subtracts the print-rounding allowance before testing the declared numerical error. Each field and multipole pair counts once, even if it leaves the interval at several settings.

| Spectrum | Signed radiation | Matched ΛCDM |
|---|---:|---:|
| ACT TT | 2,632 / 5,750 | 2,633 / 5,750 |
| ACT TE | 2,568 / 5,750 | 2,566 / 5,750 |
| ACT EE | 2,510 / 5,750 | 2,530 / 5,750 |
| Plik-lite TT | 2,479 / 2,479 | 2,479 / 2,479 |
| Plik-lite TE | 1,967 / 1,967 | 1,967 / 1,967 |
| Plik-lite EE | 1,967 / 1,967 | 1,967 / 1,967 |
| PR4 lensing PP | 0 / 2,493 | 0 / 2,493 |

For TT, TE and EE, divide CAMB's values in µK² by $(2{,}725{,}500)^2$ to compare in the receipt's dimensionless convention. PP is already dimensionless. The full Plik-lite range exceeds the per-cell allowances somewhere in this scan, even though its largest score stays well below 672.755. A score that clears the cut therefore does not validate the numerical error assigned to each input. Keep those allowances tied to the specified solver settings. These four evaluations cannot establish convergence or a uniform bound between settings.

## Drag-ruler checks in Plumb

For the same 13 DESI ratios, Plumb uses the thermodynamics ruler from each named solver and the study’s flat matter-plus-Λ late distances. The [Jhaveri point](boltzmann_points/receipts/jhaveri_scalar/report.md) gives 142.498754 Mpc with CLASS_EDE. Its ±0.02 Mpc discrepancy and ±0.0000005 Mpc print rounding give χ² ∈ [11.778015, 12.270846]. The [ACT electron-mass point](boltzmann_points/receipts/act_mass_ruler/report.md) gives 146.058847 Mpc with CLASS and its bundled BBN helium table. The ±0.002 Mpc discrepancy and the same print rounding give χ² ∈ [10.387036, 10.433081]. Each declared allowance covers the distance to the published value plus both half-last-digit rounding errors. Both upper endpoints clear 25 conditional on template transfer. The spectral table above uses distances from the solver and fixes the electron-mass point’s helium fraction to the archived value.

The [earlier receipts and executable pins](https://github.com/plumblang/hubble-tension/tree/9b7ef2e8cd173cee581cd4826085513fd7db9b47/research/boltzmann_points/receipts) record 142.498755 and 146.061766 Mpc. The current public CLASS adapter excludes reionization for its optical-depth crossing. Replaying the historical configuration on the new binary gives 146.061765 Mpc. Changing only `reio_parametrization` to `reio_none` gives 146.058847 Mpc. Making the external table paths explicit alone leaves the result at 146.061765 Mpc. This isolates a convention change in the calculation. The published electron-mass ruler is 146.06026 Mpc, within the original allowance of either calculation.

### How precise would template transfer have to be?

At each archived ruler interval, allow all 13 model ratios to shift independently by a common fractional bound. Keep the release covariance, the observation vector and the background model fixed. The [worst-case calculation](desi_transfer/README.md) brackets the largest bound guaranteed to keep χ² at or below 25. The last safe grid points are 0.5922392% for Jhaveri EDE, 0.3137170% for signed radiation, 0.7143936% for varying electron mass and 0.0518473% for the matched ΛCDM control.

These are sufficient tolerances for this cut. At the next grid step there is at least one failing direction. A larger physical shift could still pass along a different direction. The [DESI validation](https://arxiv.org/html/2503.14742v3) tests changes of fiducial cosmology. It supplies no bound on this 13-component response to an injected change of pre-recombination physics. The primary transfer question remains open.

## Reproduce

From the study root, run the three pairs with Python 3.12, uv, Make and C/C++ compilers. Use a writable cache directory on disk. The script verifies the source archives and data files by SHA-256 and matches the flagship witness coordinates to the published point. Each CLASS pair shares one fresh build. Each CAMB calculation prints the loaded library digest. Use `baseline` to evaluate the same P-ACT-lite ΛCDM point with CAMB and unit calibrations. The ACT input is the production SACC file from LAMBDA, SHA-256 `c887dc9178d81f5e5e0ce76eca0cd3c9f089056630ab78a1cc4bb28ff8751c29`. [Reproduction script and pins](../scripts/spectral_point.py) · [ACT production data](https://lambda.gsfc.nasa.gov/data/act/pspipe/sacc_files/dr6_data_cmbonly.tar.gz)

```sh
OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 uv run --python 3.12 \
  scripts/spectral_point.py all .cache/spectra
```

On macOS, set `CC` to an OpenMP-capable GNU C compiler such as `gcc-16` for CLASS_EDE. Cross-platform floating point differences affect the last digits. For example, the arm64 GCC 16.1 calculation gives Jhaveri ACT 161.4523 and Plik-lite 591.3554, with paired differences +2.0395 and −0.9941. The conditional DESI comparison gives 11.9290 and the fluid substitution gives 43.8674.

For the eight signed-radiation and matched-control receipts, build [CAMB 1.6.5](https://github.com/cmbant/CAMB/tree/53c1f1c0208f75223cf3da2b163187deb7310f42) with its pinned `forutils` submodule. The recorded executable used GNU Fortran 16.1.0 on macOS arm64 with the SDK below. Two clean builds in different directories yielded SHA-256 `51f25d8f8ffaf04d97d64cf80bc6614d912a9974dae4043cd3cb92186c1fea6f`. The first check verifies complete native receipts, including the solver, template, settings and paired comparability. The second fetches the pinned releases and independently checks the coordinates, calibration, all 47,326 primary CMB and 4,986 lensing values, the two rulers and eight scores.

```sh
work=$(mktemp -d)
git clone --no-checkout https://github.com/cmbant/CAMB.git "$work/CAMB"
git -C "$work/CAMB" checkout --detach 53c1f1c0208f75223cf3da2b163187deb7310f42
git -C "$work/CAMB" submodule update --init forutils
make -C "$work/CAMB/fortran" -j1 COMPILER=gfortran CLUSTER_SAFE=1 camb
python scripts/camb_points.py --camb "$work/CAMB/fortran/camb" --check
OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 uv run --python 3.12 \
  scripts/spectral_point.py extra_radiation .cache/spectra --check-camb-receipts
```

Use `--scan-camb-accuracy` in place of `--check-camb-receipts` to repeat the resolution checks as well. The six spectrum receipts are losslessly compressed. To verify one without a solver, run

```sh
work=$(mktemp -d)
gzip -dc research/boltzmann_points/receipts/signed_act/receipt.json.gz > "$work/receipt.json"
plumb show "$work/receipt.json"
```

The exact CLASS point replay uses [pinned executable digests](../scripts/triage.py), including the external tables checked by Plumb. These two builds used macOS 27.0.1 arm64, SDK 27.0, Apple Clang 21.0.0 (clang-2100.3.34.2) and Homebrew GCC 16.1.0. The flags remove build-directory dependencies. Two clean builds in different directories gave identical binaries. From the study root, with the Plumb binary on PATH, run

```sh
work=$(mktemp -d)
export LC_ALL=C SOURCE_DATE_EPOCH=0
git clone --no-checkout https://github.com/lesgourg/class_public.git "$work/class_public"
git -C "$work/class_public" checkout --detach 3ad9caf3f9425cc7d6e17298e82c5b7b61f7bee3
git clone --no-checkout https://github.com/mwt5345/class_ede.git "$work/class_ede"
git -C "$work/class_ede" checkout --detach 5a131c91d657dd9a7c6364cc45b038710f8d0d97
make -C "$work/class_public" -j4 MDIR=. 'LDFLAG=-fPIC -Wl,-S' CC=clang CXX=clang++ class
make -C "$work/class_ede" -j4 MDIR=. 'LDFLAG=-fPIC -Wl,-S' CC=gcc-16 'OPTFLAG=-O3 -std=gnu17' class
python scripts/triage.py --backend-only --check --class "$work/class_public/class" --class-ede "$work/class_ede/class"
```

The check compares the complete scientific receipts and Markdown reports. Omit `--check` to regenerate them with the same pins. Other builds can run the individual `plumb audit` commands using their own executable hashes. The resulting records have their own provenance. All of these are backend-evaluated points. They do not establish numerical bounds over a continuous prior.
