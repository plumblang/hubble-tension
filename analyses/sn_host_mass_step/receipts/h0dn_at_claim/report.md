# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-69a03619a40604208624cddbcfcf16346be4561fe0c7cf76ad91d514a77e9f97`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `28157c412a3ba529a0cd214a2b0af0905ff9a8fd52ad0d47c06db3e6ffa39d73`
- Inputs SHA-256: `4d895a3aa19f2147ee65d4051fe03f6e9ae33ee0902a1c27b86f18eca3c01d3b`
- Body SHA-256: `f0f0a926b264dc1bd25108674af70cc56239801079fce493c6cbda445e4cb2cf`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=10, price=9
- Fixed Parameters: `little_h = 0.73264`

## Open Goals

9 open: unproved_assumption=9

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.linearized_theta_star` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 1 |
| `conflict` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 11 |
| `open_premises` | 9 |
| `tested_domain` | 12 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 67318082083559399206682696255985211995/2658455991569831745807614120560689152  [assumptions=14, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- numeric.gl8_quadrature

- ontology.cold_dark_matter

- regime.blackbody_photon_gas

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

  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): core [desi_dr2_bao]: the declared budgets have no common witness (joint chi2 >= 67318082083559399206682696255985211995/2658455991569831745807614120560689152)  [assumptions=34, ontology=2]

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

- numeric.gl8_quadrature, ontology.standard_bbn_recombination

- numeric.gl8_quadrature, regime.early_cmb_compression

- numeric.gl8_quadrature, regime.linearized_theta_star

- ontology.cold_dark_matter, ontology.standard_bbn_recombination

- ontology.cold_dark_matter, regime.early_cmb_compression

- ontology.cold_dark_matter, regime.linearized_theta_star

- ontology.standard_bbn_recombination, regime.template_near_fiducial

- ontology.standard_bbn_recombination, stat.desi_dr2_lya_bao_shift

- regime.early_cmb_compression, regime.template_near_fiducial

- regime.early_cmb_compression, stat.desi_dr2_lya_bao_shift

- regime.linearized_theta_star, regime.template_near_fiducial

- regime.linearized_theta_star, stat.desi_dr2_lya_bao_shift

  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=183248717542241942044446744996944884047/21267647932558653966460912964485513216 dimensionless (~8.616313))  [assumptions=11, ontology=0]
