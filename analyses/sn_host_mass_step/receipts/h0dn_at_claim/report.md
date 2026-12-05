# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-5c6be8ce5b3c757bd4b5af13b288a0c7953fe8b0181566f5f911a1ba6f8c5113`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `775be40bd35627bcb9943fca81da064ab99960d4825fcd19d157ffb4829615c4`
- Inputs SHA-256: `12b3c17a341e0945f42ff79a9a6611eb3cdb9aaccf4bd422b02c0d28a36832df`
- Body SHA-256: `31c98ebaf558a6f1c2eeb9a0c20c7ef271fd4cb6b60d661cd098c148262c55eb`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=10, price=9
- Fixed Parameters: `little_h = 0.73264`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 1 |
| `conflict` | 3 |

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
