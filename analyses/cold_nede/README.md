# Cold new early dark energy

A subdominant scalar field sets the time at which a metastable vacuum decays. The extra energy raises the expansion rate before recombination and shortens the acoustic ruler. The canonical model also specifies how fluctuations in the trigger seed fluctuations in the decay products. The source fit uses both effects. [Niedermann & Sloth, §§III–IV and Table I](https://arxiv.org/pdf/2006.06686v3) · [DOI](https://doi.org/10.1103/PhysRevD.102.063527)

**Claim and witness.** The selected optimization combines Planck 2018 temperature, polarization and lensing, 6dF and SDSS MGS BAO, the joint BOSS DR12 BAO and redshift-space distortions, Pantheon, primordial helium and the SH0ES Gaussian H₀ = 74.03 ± 1.42 km s⁻¹ Mpc⁻¹. With cold NEDE the minimum χ² improves by 15.6 relative to ΛCDM on the same inputs. The archived optimizer has H₀ = 71.46053 km s⁻¹ Mpc⁻¹, ωb = 0.02296635, ωcdm = 0.1305682, f = 0.1296225 and log₁₀(m Mpc) = 2.574423. The candidate uses h = H₀/100 and ωbc = ωb + ωcdm = 0.15353455. The archive also gives ln(10¹⁰As) = 3.068168, ns = 0.9911919 and τ = 0.05718570 for the perturbation replay. The paper's H₀ = 71.4 ± 1.0 is a marginalized estimate. The input ladder, SN, CMB and helium data limit the independence of comparisons to their later reductions. [Source fit, Tables I–II](https://arxiv.org/pdf/2006.06686v3) · [Archive row](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/montepython_tree/bestfit/runNEDE_base_wH0.bestfit)

**Parameter box.** The released SH0ES-inclusive configuration samples f from 10⁻⁷ to 0.3 and log₁₀(m Mpc) from 1.3 to 3.3. Its h, ωb and ωcdm entries specify no finite endpoints. The exploratory search uses the study's h ∈ [0.6, 0.8] and ωb ∈ [0.0214, 0.0234]. We extend the study's ωbc upper endpoint from 0.15 to 0.16, the next hundredth above the source optimizer, retaining the lower endpoint of 0.13. At the claim, only the cosmological coordinates are pinned. The source's Pantheon magnitude nuisance (−19.30048 mag) belongs to its own photometry. In the primary scope, 77 Pantheon+ calibrator light curves and the 20 Pantheon+ redshift bins share M_B ∈ [−19.6, −19.1] mag. Their joint comparison carries the calibrator–bin cross-covariance projected from the same release. The witness uses the shape-only generalized least-squares magnitude of −19.31561664 mag at the pinned cosmology and the 0.2 Gyr lower endpoint of the study's [0.2, 0.4] Gyr formation-delay interval. The historical primary calibration used the R22 full-fit magnitude marginal. The Dovekie scope retains that marginal and profiles a separate photometric offset over [−1, 1] mag. [Run parameters](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/montepython_tree/input/runNEDE_base_wH0.param) · [Shared conventions](../../README.md#shared-conventions)

**Transition and closure.** Write H₁₀₀ = 100 km s⁻¹ Mpc⁻¹ and T = (0.2 mc/H₁₀₀)². In units of today's critical density at h = 1 the vacuum density before decay is A = fT. After decay its density is A(aₜ/a)⁵ because w = 2/3. The candidate subtracts the remaining density Aaₜ⁵ from today's cosmological constant. The transition solves H²(aₜ)/H₁₀₀² = T including the undecayed vacuum. The numerical bracket 100 ≤ 1/aₜ ≤ 100,000 surrounds the physical range estimated after Eq. (123a). At the archived point the candidate gives zₜ = 4959.76 and f(aₜ) = 0.12962250. At a = 10⁻⁹ the fraction is 1.57 × 10⁻²². Standard stellar and nuclear physics apply in this approximation. The native run evolves the paper's small trigger with ϕᵢ/MPl = 10⁻⁴. Both calculations use two massless neutrinos and one 0.06 eV neutrino with N_eff = 3.046, with the study's single-momentum approximation in the candidate. Later models with a freely clustering trigger relic or a time-dependent equation of state have different transfer functions. [Source Eqs. (21), (67), (122)–(123) and §IV.A](https://arxiv.org/pdf/2006.06686v3) · [Updated model](https://arxiv.org/html/2408.14537v2)

**What the scopes test.** The candidate integrates the photon–baryon sound speed using the modified H on both sides of the transition. It uses the study's standard fits for the drag and last-scattering epochs. Its late distances, expansion rates and age use the matter-plus-Λ approximation. Minimal coupling preserves photon number and standard stellar gravity. It predicts zero differential correction to the Cepheid and TRGB indicators. The source matches density and velocity perturbations on the constant-trigger hypersurface, with rest-frame sound speed squared 2/3 and vanishing viscosity. Those perturbations affect the CMB spectra, matter transfer and lensing. A geometric match alone cannot establish the early-CMB compression or bound the DESI DR2 template error. The candidate withholds both premises. A resolution claim would require one cosmology to pass model-specific TT/TE/EE and lensing and qualified BAO as well as the covered blocks. [Original perturbation matching, §III](https://arxiv.org/pdf/2006.06686v3) · [DESI DR2 BAO, Appendix A](https://arxiv.org/abs/2503.14738v3)

**Abundance sensitivity.** At the archived baryon density, the Fields central-rate fit gives 10⁵ D/H = 2.45693 against Cooke's 2.527 ± 0.030 (χ² = 5.46, budget 9). The PArthENoPE central-rate fit in `cold_nede_parthenope` gives 2.41326 (χ² = 14.37) for the same cosmology. That conflict is conditional on the nuclear-rate prescription and on this pinned point. The paper's BBN constraint was a helium observation. [Fields et al., Eqs. (16)–(17) and (A24)](https://arxiv.org/abs/1912.01132v1) · [Pisanti et al., Appendix B](https://arxiv.org/abs/2011.11537v1) · [Cooke et al., Eq. (10)](https://arxiv.org/abs/1710.11129)

Reconstructing the seven Cooke absorbers in log abundance gives χ² = 14.69. Adding J1332+0052 still exceeds 9 at every nonsingular correlation of the two log estimates with fixed marginal errors. Allowing the three deuterium-burning rates to vary in the published seven-system likelihood gives χ² = 3.125. [Absorber and rate checks](../../research/bbn_rates/README.md#which-absorbers-drive-the-fixed-rate-conflicts)

The [September 2024 PRIMAT table](../../research/bbn_rates/README.md#cold-nede-with-unknown-dh-error-correlation) gives a different result at the same baryon density. Even the largest allowed residual variance leaves χ² at least 10.5647 on the standard row and 10.4903 for the literal ΔN = 0.002 offset, against 9. These two conventions test sensitivity to the radiation input. Both calculations assume the tabulated network applies to this expansion history. Neither resolves that transfer or changes the primary audit.

## Reference calculations

The reference run uses TriggerCLASS to match trigger fluctuations across the transition and compute the total-matter power spectrum. The last column evaluates the candidate's background equations independently with SciPy. The acoustic angles use different epochs, the standard fitted epoch in the candidate and the visibility maximum in TriggerCLASS. [Reproduction script](reference.py) · [TriggerCLASS source](https://github.com/NEDE-Cosmo/TriggerCLASS/tree/c1fd794f24122522704f41654276a6f7a36e9011)

| Quantity, calibrated joint optimizer | Source archive | TriggerCLASS replay | Candidate background |
|---|---:|---:|---:|
| Transition redshift | 4959.645 | 4959.64509 | 4959.76135 |
| NEDE fraction at transition | 0.1296225 (input) | 0.129632 | 0.12962250 |
| Density at 2aₜ divided by the initial density | 1/32 (Eq. 67) | 0.03125194 | 1/32 |
| Baryon drag redshift | — | 1062.10773 | 1062.05284 |
| Baryon drag ruler (Mpc) | 140.8752 | 140.87517 | 140.88187 |
| 100θ | — | 1.041313 | 1.040688 |
| H(0.51) (km s⁻¹ Mpc⁻¹) | — | 94.20544 | 94.19721 |
| D_M(0.8)/r_d | — | 19.36376 | 19.36404 |
| Age (Gyr) | — | 13.16384 | 13.16822 |
| σ₈ (total matter) | 0.8406627 | 0.840617 | — |

The trigger supplied 5.86 × 10⁻⁹ of the total density at transition in the archived configuration. The sound horizon differs by 0.0067 Mpc between the fluid diagnostic and TriggerCLASS at this point. In the Table I NEDE column without SH0ES, holding log₁₀(m Mpc) = 2.58 fixed and using the rounded joint fit gives zₜ = 5106.80, r_d = 143.77786 Mpc and σ₈ = 0.82618, against the printed 5110, 143.8 and 0.826. These two replay points establish neither a uniform model-discrepancy bound nor a transfer of the DESI correlation-function template. The original multi-experiment likelihood was not rerun. [Source Table I](https://arxiv.org/pdf/2006.06686v3) · [Archived optimizer](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/montepython_tree/bestfit/runNEDE_base_wH0.bestfit)

To reproduce, build the linked TriggerCLASS revision (`make CC=gcc OPTFLAG='-O2 -std=gnu17' class` with GNU C) and run `python reference.py /path/to/TriggerCLASS` with NumPy and SciPy. Add `--fixed-mass` to use the rounded uncalibrated Table I coordinates.

## ACT spectra at the archived point

The [native checks](trigger_act.plumb) put the archived Cold NEDE cosmology **above the ACT DR6 cut of 164.216 for every allowed calibration** in twelve numerical runs. We used six settings with the original CLASS RECFAST calculation and repeated them with full hydrogen physics in the bundled 2011 HyRec code using the TriggerCLASS background. The same solver and two recombination choices both accept the [P-ACT-lite flat ΛCDM control](../../baseline/matched_lcdm_act.plumb) at its own published calibration. The [receipt](controls/trigger_act/report.md) is a fixed-point sensitivity test, separate from the expansion campaign.

| Base calculation | Cold NEDE χ² | Flat ΛCDM χ² |
|---|---:|---:|
| CLASS RECFAST | 172.655 | 157.279 |
| Full hydrogen calculation with TriggerCLASS H(z) | 170.926 | 156.757 |

All four entries use A = 1.000970418 and P = 1.002238754 from the flat minimum. The flat run uses the minimum's helium fraction and N_eff = 3.044 with one 0.06 eV thermal species. Cold NEDE keeps the source's helium prescription and N_eff = 3.046. Each comparison uses all 135 [ACT DR6 CMB-only bands](https://arxiv.org/abs/2503.14452v2), the full covariance, foreground-marginalization assumptions and an independent ((A − 1)/0.003)² penalty. The cut is a working budget on 136 entries. It has no fitted-parameter or multiple-test significance calibration here.

### A recombination control

Setting `recombination = HyRec` in this particular checkout selects [MODEL = RECFAST](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/hyrec/history.h#L12-L20) inside the bundled code. That effective hydrogen treatment differs from the default CLASS RECFAST implementation. Also, [its internal expansion formula](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/hyrec/history.c#L68-L98) uses [matter, curvature, smooth dark energy and radiation parameters](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/source/thermodynamics.c#L3152-L3165) and omits the decaying fluid. At the Cold NEDE point, TriggerCLASS H divided by that internal rate is 1.00511 at z = 1100 and 1.07093 at z = 4959. The [small source patch](trigger_background.patch) reads H(z) in inverse seconds from the same background interpolator as [CLASS RECFAST](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/source/thermodynamics.c#L3894-L3915). The hydrogen switch is changed independently.

| Bundled hydrogen treatment, base resolution | Internal H(z) | TriggerCLASS H(z) |
|---|---:|---:|
| Simplified hydrogen atom | 163.826 at one calibration | 163.452 at the same calibration |
| Full radiative transfer | >166.30 for all calibrations | >167.44 for all calibrations |

The simplified runs use A = 1.0041, P = 1.0008, selected using these ACT data. They show that changing only the expansion input leaves an acceptable calibration. Changing the hydrogen calculation removes it with either expansion input. The test fixes the archived coordinates throughout. A refit across the source prior or a different recombination release requires a separate calculation.

### How the calibration bound works

In the [band table](trigger_act.csv), each spectrum is a decimal window sum in μK² from the production FITS file. For a fixed 135-vector w and band residual r, the covariance inequality gives χ² ≥ (wᵀr)²/(wᵀΣw). To choose w, whiten the `full_lens` column and the observed bands by a Cholesky factor of Σ in μK⁴, fit three separate TT, TE and EE amplitudes, apply the inverse transposed factor to the whitened residual, then round to 11 decimal places. The inequality holds for any such direction. The checks use the rounded vector directly.

Plumb bounds wᵀΣw below 167.457 μK⁴. It sums each polarization before applying the released factors 1/A², 1/(A²P) and 1/(A²P²). Throughout A ∈ [0.5, 1.5], P ∈ [0.9, 1.1] it obtains wᵀr > 167.45 μK² for both direct-background calculations at every setting. This gives χ² > 167.44 even before the calibration penalty. A further shift of up to 1.62 μK² in this **projected residual after calibration** would leave the score above the cut. This is a sensitivity margin. The solver's actual error in that direction is unknown. An [independent rational calculation](../../scripts/test_trigger_act.py) checks the endpoints and interior extrema in 1/P.

The base run uses lensed spectra to ℓ = 9000 and the archived inputs with the bundled HMcode nonlinear prescription. The lens setting adds `cl_permille.pre` and `accurate_lensing = 1`. The fine setting also takes ℓ to 11050 with `l_linstep = 20`, `l_logstep = 1.06` and `k_step_sub = 0.035`. The wide run changes only the base matter-power request from 1 to 100 h/Mpc. The solver reports a return to linear power above z ≈ 5.2–5.3 (≈7.3 in the wide run). Two further controls use linear matter power alone or Halofit at the base resolution. Halofit reports its fallback near z = 5.8. The same lower bound survives both changes. These variations supply no uniform accuracy bound and leave the nonlinear prescription open.

### Perturbation control at unchanged expansion

The optional junction check uses the original CLASS RECFAST run with linear matter power and unit calibration. Switching [Junction_tag from 1 to 0](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/source/perturbations.c#L5247-L5268) sets the matching amplitude to zero. This artificial control leaves the printed background byte-identical and the ruler at 140.875165 Mpc. ACT changes from 175.613 to 297.159 and Plik-lite from 586.257 to 1000.526. Halving the background step and doubling the transition resolution gives 175.606 and 297.088 for ACT, 586.267 and 1000.268 for Plik-lite, with the same 140.875386 Mpc ruler in both runs. A matching ruler alone therefore cannot establish a matching CMB response. The two likelihoods overlap and are scored separately.

### Reproduce

From the repository root, `plumb check analyses/cold_nede/trigger_act.plumb --locked` replays the inequalities and comparisons without a solver. To reproduce the [upstream calculation](spectra.py), use GNU C with OpenMP and the pinned Python dependencies. The script downloads the hash-checked [TriggerCLASS source](https://github.com/NEDE-Cosmo/TriggerCLASS/tree/c1fd794f24122522704f41654276a6f7a36e9011), ACT windows and likelihoods, builds temporary variants, checks the cosmological coordinates against the witness and refuses unused inputs or any change to a band sum.

```sh
CC=gcc-16 OPENBLAS_NUM_THREADS=1 uv run --python 3.12 analyses/cold_nede/spectra.py \
  --cache /path/to/inputs --profiles base lens wide linear halofit --junction
CC=gcc-16 OPENBLAS_NUM_THREADS=1 uv run --python 3.12 analyses/cold_nede/spectra.py \
  --cache /path/to/inputs --profiles fine
```

The fine calculation can exceed 18 GB of memory. Exact print replay can depend on the compiler and libraries. The archived results use macOS arm64, GCC 16.1.0, GNU C17, `-O2` and one solver thread. Every run prints the executable SHA-256. The source tarball SHA-256 is `3c4111cb46359999f71e44005d1ba2765c2db4cf46f7fe2e87c84b469665c690`.

## Expansion audit

The pinned cosmology is **incomplete**. The CMB and DESI comparisons each lack their required transfer premise. At the witness, the 77-light-curve Pantheon+ calibration gives χ² = 4.91329 against 9, and Pantheon+ shape gives 32.30344 against 40. These are marginal block values. The joint check includes their cross-covariance and certifies a common witness on the covered observations at χ² ≈ 55.83746. The other individual blocks give χ² = 5.46 for deuterium with Fields central rates, 0.31 for helium, 6.82 for chronometers and 6.59 for cluster age. The separate PArthENoPE deuterium check crosses its budget at the same pinned cosmology. The full audit remains incomplete because the two transfer premises are open. [Study protocol](../../ROADMAP.md)

## Final scope receipts

| Scope run | Verdict |
|---|---|
| [primary_box](receipts/primary_box/report.md) | `incomplete` |
| [primary_witness](receipts/primary_witness/report.md) | `incomplete` |
| [parthenope_at_claim](receipts/parthenope_at_claim/report.md) | `contradicted` |
| [growth](receipts/growth/report.md) | `incomplete` |
| [growth_at_claim](receipts/growth_at_claim/report.md) | `incomplete` |
| [dovekie](receipts/dovekie/report.md) | `incomplete` |
| [dovekie_at_claim](receipts/dovekie_at_claim/report.md) | `incomplete` |
| [h0dn](receipts/h0dn/report.md) | `incomplete` |
| [h0dn_at_claim](receipts/h0dn_at_claim/report.md) | `incomplete` |
| [same_host](receipts/same_host/report.md) | `unaffected` |
| [same_host_at_claim](receipts/same_host_at_claim/report.md) | `unaffected` |
| [duality](receipts/duality/report.md) | `incomplete` |
| [duality_at_claim](receipts/duality_at_claim/report.md) | `incomplete` |
| [bbn](receipts/bbn/report.md) | `unaffected` |
| [bbn_at_claim](receipts/bbn_at_claim/report.md) | `unaffected` |
