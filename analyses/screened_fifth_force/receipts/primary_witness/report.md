# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-01a4eac416b048f5ddc47aead396461369b033205da7154ce6a88bc7e3fe3c41`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `82135b29a966a25338a0ee268261ad22a4e502cbc9e17f6b4107586081175eeb`
- Inputs SHA-256: `40bbfce0748ebc5b0e01423eabf28cf3710245f1babddf32992051ca695bd0c6`
- Body SHA-256: `6a961b6654427d1b9249081d355ec850f50040ab73d954857a2fd353e0978cb8`

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7
- Accommodation: x only fit conflict core [pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed] relabeling [calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.pantheon_cepheid_distances, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_compressed, stat.gaussian_geometric]

## Open Goals

11 open: unproved_assumption=11

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` |  | `regime.bbn_equivalent_radiation` (regime_approximation) is not discharged: Constant equivalent radiation at weak freezeout |
| `unproved_assumption` | `regime.blackbody_photon_gas` |  | `regime.blackbody_photon_gas` (regime_approximation) is not discharged: The CMB monopole is a Planck spectrum, so its energy density is a_rad * T^4. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.fields_central_rates` |  | `regime.fields_central_rates` (regime_approximation) is not discharged: Fields et al., arXiv:1912.01132v1, Eqs. 16–17 and A24, central rates, neutron lifetime 879.4 s and T_CMB = 2.7255 K. Off-pivot sensitivity has no uniform residual certificate. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.hyrec_camb_epochs` |  | `regime.hyrec_camb_epochs` (regime_approximation) is not discharged: Standard drag and optical-depth epochs from local HyRec-2 fits with CAMB convention offsets |
| `unproved_assumption` | `regime.linearized_theta_star` |  | `regime.linearized_theta_star` (regime_approximation) is not discharged: First-order response at the DESI early-CMB mean densities. The 0.00002161 rad triangle bound combines the 0.0000215 rad flat T1 certificate in scripts/certify_theta.py at plumb-hubble 79c9fb92e0b4b2a791eb3288c64f59e5f10cbc46 with the affine coefficient change. It covers h in [0.6, 0.8], omega_b in [0.0214, 0.0234], omega_bc in [0.13, 0.15], and N_eff = 3.046 with the same background and recombination prescriptions. A uniform bound relative to a Boltzmann and recombination calculation remains open. |
| `unproved_assumption` | `regime.radiation_matter_drag` |  | `regime.radiation_matter_drag` (regime_approximation) is not discharged: Relativistic neutrinos and negligible early dark energy |
| `unproved_assumption` | `regime.single_momentum_neutrino` |  | `regime.single_momentum_neutrino` (regime_approximation) is not discharged: Relativistic neutrinos in the early sound integral and single-momentum massive species in the distance |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 9 |

- Assumptions: 0 discharged, 3 postulates, 20 calibration floor, 11 burn-down targets, 54 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=245503780720119355792490265387168502781/2722258935367507707706996859454145691648 dimensionless (~0.090184))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=245284817825951069003071769588975176623/21267647932558653966460912964485513216 dimensionless (~11.533237))  [assumptions=17, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2188037416165320116779814377631575153763289/348449143727040986586495598010130648530944 dimensionless (~6.279359))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=2054420680691403219513090729886887066278076171875/1644189341997265782979145436805818397112924110848 dimensionless (~1.249504))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2=7263861502424064609879304468750482990218185831/1973827947540204899400563406250000000000000000 dimensionless (~3.680088))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[262832074377980977765/4611686018427387904, 1051328297511923911063/18446744073709551616] (~[56.992621, 56.992621]))  [assumptions=88, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=161522927228819292798067699087409228007/680564733841876926926749214863536422912 dimensionless (~0.237337))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[4330766030371999/144115188075855872, 4330766030372377/144115188075855872] (~[0.030051, 0.030051]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1193541849471011/35184372088832, 149192731183905/4398046511104] (~[33.9225, 33.9225]))  [assumptions=10, ontology=1]
