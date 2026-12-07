# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-5e9438a599f995c96527f565e8f463fe75ea5b0ee69e9d497d74ee2cf0b2aafb`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `031f2961c50e4fb3a15c3c35ddff2788e07657cc64296c7843bd17764935c80d`
- Inputs SHA-256: `d82b31712dc64bc049d025c59a1744c051f16e8a9e2c097f12ca178b66ce556c`
- Body SHA-256: `5fa42856b393cabdee222ccb26568b0923adf2e1a54b3fe698a50dbf0d320d4e`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=6, price=3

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
| `compared` | 8 |
| `conflict` | 1 |

- Assumptions: 0 discharged, 2 postulates, 20 calibration floor, 11 burn-down targets, 45 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=250332641622276224481455296882859505717/2722258935367507707706996859454145691648 dimensionless (~0.091958))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=246487564065750248615088988768047663343/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2187779934718500167937895319722473376689575/348449143727040986586495598010130648530944 dimensionless (~6.27862))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=384524593647604221505693963306815358681/340282366920938463463374607431768211456 dimensionless (~1.130016))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=7066037791995669177921420260719170675075666831/1973827947540204899400563406250000000000000000 dimensionless (~3.579865))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=78, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.codata_2022

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- ontology.standard_bbn_recombination

- regime.blackbody_photon_gas

- regime.early_cmb_compression

- regime.gl8_quadrature

- regime.hyrec_camb_epochs

- regime.linearized_theta_star

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.bc

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=324558208603815608030919166601677354793/1361129467683753853853498429727072845824 dimensionless (~0.238448))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[328250793833/18446744073709551616, 164125396917/9223372036854775808] (~[1.7795e-8, 1.7795e-8]))  [assumptions=13, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=8, ontology=0]
