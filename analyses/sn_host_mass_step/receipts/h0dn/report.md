# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-cce1ce88c8a70338b029511e6db7e6f4a7a5ecaef09de0563e586a52514369a4`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `907afabb53d0715766cedb8899bc68f35c7f74d4a9ea301df04f4149ceb1f9b2`
- Inputs SHA-256: `c80a90fcd6ab24a0cc58046909a9d54c59d16e8c1600a33e9100c867a8ec9b1b`
- Body SHA-256: `c64870e572e2f9ac62d1f7bd8b440f10a6084dd9438886bd184c0908c1e74fbd`

## Experiment `h0dn`

Theory `sn_host_mass_step_h0dn`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_conflict`
- empirical `conflict`
- scope `complete`
- surplus `not_assessed`
- domain `sn_host_mass_step_h0dn  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `delay`
- conflicts `std.cosmology.expansion.h0dn::global_joint`
- premises `open=9`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=0, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=10, price=9
- Study admission `within_limits`
  - std.cosmology.expansion.h0dn  price <= 12  actual=9  met
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=0  met

## Open Goals

9 open: unproved_assumption=9

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `numerical` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `regime` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `regime` | — |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` | `regime` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `regime` | — |
| `unproved_assumption` | `regime.linearized_theta_star` | `regime` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `regime` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 3 |
| `conflict` | 1 |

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  by consistency_graph  [assumptions=14, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): core [h0dn_v00_h0_mb,planck_pr4_camspec_compressed]: the budget projections on little_h are disjoint  by consistency_graph  [assumptions=34, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- ontology.standard_bbn_recombination

- regime.blackbody_photon_gas

- regime.early_cmb_compression

- regime.h0dn_flow_cosmography

- regime.hyrec_camb_epochs

- regime.linearized_theta_star

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.h0dn_gls

- stat.h0dn_range_projection

- stat.n4258_anchor_photometry_gaussian

- std.cosmology.expansion.h0dn::global_joint::box.M_B

- std.cosmology.expansion.h0dn::global_joint::box.b

- std.cosmology.expansion.h0dn::global_joint::box.bc

- std.cosmology.expansion.h0dn::global_joint::box.little_h

  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=290456294212682792528326325839604127495/5444517870735015415413993718908291383296 dimensionless (~0.053348))  by consistency_graph  [assumptions=11, ontology=0]
