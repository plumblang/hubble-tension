# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-866be42e848efc2881f77c6078fe978973c998bf4870486d28e033f8d0903c4c`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `8f53505b28aadcaaabab28305369bddb0eba59b92c8f007556677d0ac97d2347`
- Inputs SHA-256: `57cca5412dc03d7f97a349873506e0cb63f1bcfe5ac936c61c118ac54836f389`
- Body SHA-256: `abc6204a9e8853acf4215bb3b36cb9ab0f03b301d6097672c19359514dbc2ad6`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=10, price=9
- Fixed Parameters: `little_h = 0.73264`

## Open Goals

9 open: unproved_assumption=9

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.blackbody_photon_gas` |  | `regime.blackbody_photon_gas` (regime_approximation) is not discharged: The CMB monopole is a Planck spectrum, so its energy density is a_rad * T^4. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` |  | `regime.h0dn_flow_cosmography` (regime_approximation) is not discharged: Use the released low-redshift flow reduction at q0=-0.55 and j0=1. |
| `unproved_assumption` | `regime.hyrec_camb_epochs` |  | `regime.hyrec_camb_epochs` (regime_approximation) is not discharged: Standard drag and optical-depth epochs from local HyRec-2 fits with CAMB convention offsets |
| `unproved_assumption` | `regime.linearized_theta_star` |  | `regime.linearized_theta_star` (regime_approximation) is not discharged: First-order response at the DESI early-CMB mean densities. The 0.00002161 rad triangle bound combines the 0.0000215 rad flat T1 certificate in scripts/certify_theta.py at plumb-hubble 79c9fb92e0b4b2a791eb3288c64f59e5f10cbc46 with the affine coefficient change. It covers h in [0.6, 0.8], omega_b in [0.0214, 0.0234], omega_bc in [0.13, 0.15], and N_eff = 3.046 with the same background and recombination prescriptions. A uniform bound relative to a Boltzmann and recombination calculation remains open. |
| `unproved_assumption` | `regime.radiation_matter_drag` |  | `regime.radiation_matter_drag` (regime_approximation) is not discharged: Relativistic neutrinos and negligible early dark energy |
| `unproved_assumption` | `regime.single_momentum_neutrino` |  | `regime.single_momentum_neutrino` (regime_approximation) is not discharged: Relativistic neutrinos in the early sound integral and single-momentum massive species in the distance |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 1 |
| `conflict` | 3 |

- Assumptions: 0 discharged, 2 postulates, 11 calibration floor, 9 burn-down targets, 12 tested domain

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 538544656668459098463300771058034844913/21267647932558653966460912964485513216  [assumptions=14, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- ontology.cold_dark_matter

- regime.blackbody_photon_gas

- regime.gl8_quadrature

- regime.hyrec_camb_epochs

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- regime.template_near_fiducial

- stat.desi_dr2_lya_bao_shift

- stat.gaussian_compressed

- std.cosmology.expansion.h0dn::bao_desi_dr2::box.b

- std.cosmology.expansion.h0dn::bao_desi_dr2::box.bc

- std.cosmology.expansion.h0dn::bao_desi_dr2::box.little_h

  - std.cosmology.expansion.h0dn::early_cmb CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [planck_pr4_camspec_compressed]; joint chi2 >= 67683656021466029000528103792118395283097346307724921772465938104554356156469968289/655916841683280156681209354199305563258234240005492931821568000000000000000000000  [assumptions=13, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- ontology.standard_bbn_recombination

- regime.blackbody_photon_gas

- regime.early_cmb_compression

- regime.hyrec_camb_epochs

- regime.linearized_theta_star

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.gaussian_compressed

- std.cosmology.expansion.h0dn::early_cmb::box.b

- std.cosmology.expansion.h0dn::early_cmb::box.bc

- std.cosmology.expansion.h0dn::early_cmb::box.little_h

  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): core [desi_dr2_bao]: the declared budgets have no common witness (joint chi2 >= 538544656668459098463300771058034844913/21267647932558653966460912964485513216)  [assumptions=34, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- regime.blackbody_photon_gas

- regime.hyrec_camb_epochs

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.gaussian_compressed

- std.cosmology.expansion.h0dn::global_joint::box.b

- std.cosmology.expansion.h0dn::global_joint::box.bc

- std.cosmology.expansion.h0dn::global_joint::box.little_h

- ontology.cold_dark_matter, ontology.standard_bbn_recombination

- ontology.cold_dark_matter, regime.early_cmb_compression

- ontology.cold_dark_matter, regime.linearized_theta_star

- ontology.standard_bbn_recombination, regime.gl8_quadrature

- ontology.standard_bbn_recombination, regime.template_near_fiducial

- ontology.standard_bbn_recombination, stat.desi_dr2_lya_bao_shift

- regime.early_cmb_compression, regime.gl8_quadrature

- regime.early_cmb_compression, regime.template_near_fiducial

- regime.early_cmb_compression, stat.desi_dr2_lya_bao_shift

- regime.gl8_quadrature, regime.linearized_theta_star

- regime.linearized_theta_star, regime.template_near_fiducial

- regime.linearized_theta_star, stat.desi_dr2_lya_bao_shift

  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=183248717542241942044446744996944884047/21267647932558653966460912964485513216 dimensionless (~8.616313))  [assumptions=11, ontology=0]
