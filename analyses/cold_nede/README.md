# Cold new early dark energy

A subdominant scalar field sets the time at which a metastable vacuum decays. The extra energy raises the expansion rate before recombination and shortens the acoustic ruler. The canonical model also specifies how fluctuations in the trigger seed fluctuations in the decay products. The source fit uses both effects. [Niedermann & Sloth, §§III–IV and Table I](https://arxiv.org/pdf/2006.06686v3) · [DOI](https://doi.org/10.1103/PhysRevD.102.063527)

**Claim and witness.** The selected optimization combines Planck 2018 temperature, polarization and lensing, 6dF and SDSS MGS BAO, the joint BOSS DR12 BAO and redshift-space distortions, Pantheon, primordial helium and the SH0ES Gaussian H₀ = 74.03 ± 1.42 km s⁻¹ Mpc⁻¹. With cold NEDE the minimum χ² improves by 15.6 relative to ΛCDM on the same inputs. The archived optimizer has H₀ = 71.46053 km s⁻¹ Mpc⁻¹, ωb = 0.02296635, ωcdm = 0.1305682, f = 0.1296225 and log₁₀(m Mpc) = 2.574423. The candidate uses h = H₀/100 and ωbc = ωb + ωcdm = 0.15353455. The archive also gives ln(10¹⁰As) = 3.068168, ns = 0.9911919 and τ = 0.05718570 for the perturbation replay. The paper's H₀ = 71.4 ± 1.0 is a marginalized estimate. The input ladder, SN, CMB and helium data limit the independence of comparisons to their later reductions. [Source fit, Tables I–II](https://arxiv.org/pdf/2006.06686v3) · [Archive row](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/montepython_tree/bestfit/runNEDE_base_wH0.bestfit)

**Parameter box.** The released SH0ES-inclusive configuration samples f from 10⁻⁷ to 0.3 and log₁₀(m Mpc) from 1.3 to 3.3. Its h, ωb and ωcdm entries specify no finite endpoints. The exploratory search uses the study's h ∈ [0.6, 0.8] and ωb ∈ [0.0214, 0.0234]. We extend the study's ωbc upper endpoint from 0.15 to 0.16, the next hundredth above the source optimizer, retaining the lower endpoint of 0.13. At the claim, only the cosmological coordinates are pinned. The source's Pantheon magnitude nuisance (−19.30048 mag) belongs to its own photometry. In the primary scope, 77 Pantheon+ calibrator light curves and the 20 Pantheon+ redshift bins share M_B ∈ [−19.6, −19.1] mag. Their joint comparison carries the calibrator–bin cross-covariance projected from the same release. The witness uses the shape-only generalized least-squares magnitude of −19.31561664 mag at the pinned cosmology and the 0.2 Gyr lower endpoint of the study's [0.2, 0.4] Gyr formation-delay interval. The historical primary calibration used the R22 full-fit magnitude marginal. The Dovekie scope retains that marginal and profiles a separate photometric offset over [−1, 1] mag. [Run parameters](https://github.com/NEDE-Cosmo/TriggerCLASS/blob/c1fd794f24122522704f41654276a6f7a36e9011/montepython_tree/input/runNEDE_base_wH0.param) · [Shared conventions](../../README.md#shared-conventions)

**Transition and closure.** Write H₁₀₀ = 100 km s⁻¹ Mpc⁻¹ and T = (0.2 mc/H₁₀₀)². In units of today's critical density at h = 1 the vacuum density before decay is A = fT. After decay its density is A(aₜ/a)⁵ because w = 2/3. The candidate subtracts the remaining density Aaₜ⁵ from today's cosmological constant. The transition solves H²(aₜ)/H₁₀₀² = T including the undecayed vacuum. The numerical bracket 100 ≤ 1/aₜ ≤ 100,000 surrounds the physical range estimated after Eq. (123a). At the archived point the candidate gives zₜ = 4959.76 and f(aₜ) = 0.12962250. At a = 10⁻⁹ the fraction is 1.57 × 10⁻²². Standard stellar and nuclear physics apply in this approximation. The native run evolves the paper's small trigger with ϕᵢ/MPl = 10⁻⁴. Both calculations use two massless neutrinos and one 0.06 eV neutrino with N_eff = 3.046, with the study's single-momentum approximation in the candidate. Later models with a freely clustering trigger relic or a time-dependent equation of state have different transfer functions. [Source Eqs. (21), (67), (122)–(123) and §IV.A](https://arxiv.org/pdf/2006.06686v3) · [Updated model](https://arxiv.org/html/2408.14537v2)

**What the scopes test.** The candidate integrates the photon–baryon sound speed using the modified H on both sides of the transition. It uses the study's standard fits for the drag and last-scattering epochs. Its late distances, expansion rates and age use the matter-plus-Λ approximation. Minimal coupling preserves photon number and standard stellar gravity. It predicts zero differential correction to the Cepheid and TRGB indicators. The source matches density and velocity perturbations on the constant-trigger hypersurface, with rest-frame sound speed squared 2/3 and vanishing viscosity. Those perturbations affect the CMB spectra, matter transfer and lensing. A geometric match alone cannot establish the early-CMB compression or bound the DESI DR2 template error. The candidate withholds both premises. A resolution claim would require one cosmology to pass model-specific TT/TE/EE and lensing and qualified BAO as well as the covered blocks. [Original perturbation matching, §III](https://arxiv.org/pdf/2006.06686v3) · [DESI DR2 BAO, Appendix A](https://arxiv.org/abs/2503.14738v3)

**Abundance sensitivity.** At the archived baryon density, the Fields central-rate fit gives 10⁵ D/H = 2.45693 against Cooke's 2.527 ± 0.030 (χ² = 5.46, budget 9). The PArthENoPE central-rate fit in `cold_nede_parthenope` gives 2.41326 (χ² = 14.37) for the same cosmology. That conflict is conditional on the nuclear-rate prescription and on this pinned point. The paper's BBN constraint was a helium observation. [Fields et al., Eqs. (16)–(17) and (A24)](https://arxiv.org/abs/1912.01132v1) · [Pisanti et al., Appendix B](https://arxiv.org/abs/2011.11537v1) · [Cooke et al., Eq. (10)](https://arxiv.org/abs/1710.11129)

Reconstructing the seven Cooke absorbers in log abundance gives χ² = 14.69. Adding J1332+0052 still exceeds 9 at every nonsingular correlation of the two log estimates with fixed marginal errors. Allowing the three deuterium-burning rates to vary in the published seven-system likelihood gives χ² = 3.125. [Absorber and rate checks](../../research/bbn_rates/README.md#which-absorbers-drive-the-fixed-rate-conflicts)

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
