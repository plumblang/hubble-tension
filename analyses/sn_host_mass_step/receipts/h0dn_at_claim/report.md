# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-d53e2ee20a77fcd73f755fc809f66c879ff2a9cde4eda0922ee090f9c7d56e16`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `775be40bd35627bcb9943fca81da064ab99960d4825fcd19d157ffb4829615c4`
- Inputs SHA-256: `12b3c17a341e0945f42ff79a9a6611eb3cdb9aaccf4bd422b02c0d28a36832df`
- Body SHA-256: `6eb7d400d28688d02b5b3f1df5abf91b6dceb83d31cb7a6e86a7de8a3bebdc72`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 266590790974525329952912107535649041823/10633823966279326983230456482242756608  [assumptions=14, ontology=1]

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

  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [planck_pr4_camspec_compressed]; joint chi2 >= 67683656021466029000528103792118395283097346307724921772465938104554356156469968289/655916841683280156681209354199305563258234240005492931821568000000000000000000000  [assumptions=34, ontology=2]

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

- std.cosmology.expansion.h0dn::global_joint::box.b

- std.cosmology.expansion.h0dn::global_joint::box.bc

- std.cosmology.expansion.h0dn::global_joint::box.little_h

Conflict core enumeration is incomplete.

  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=366497435084483884088893489993889768093/42535295865117307932921825928971026432 dimensionless (~8.616313))  [assumptions=11, ontology=0]
