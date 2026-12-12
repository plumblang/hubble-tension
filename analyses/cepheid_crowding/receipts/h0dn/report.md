# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-c2ba99ebf40feaefc753478b6e1ef5bed552ff066b9a7d50c5ce8190c8e7b2ae`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `2c5e66f66ce4f7ef976c807503bb5d60e38d54995c3a8ae12657b436027c6746`
- Inputs SHA-256: `0f51d0ddd3e9ce2845b6e323cec3eec3e158b33b0a8e106423d47a00a1f210eb`
- Body SHA-256: `6bb90d5118ad13cef686f29ae0d4613a175166495f5ab5ce55a8cdbf9e65f355`

## Experiment `h0dn`

Theory `cepheid_crowding`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `fraction`, `little_h`, `sigma8`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `cepheid_crowding  declared_domain`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `M_B, delay, sigma8, fraction`
- unused `fraction, sigma8`
- missing premises `regime.h0dn_flow_cosmography, stat.h0dn_gls, stat.h0dn_range_projection`
- premises `open=9`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=3, dropped_assumptions=6, candidate_assumptions=5, price=11
- Study admission `within_limits`
  - std.cosmology.expansion.h0dn  price <= 12  actual=11  met
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=2  met

## Open Goals

10 open: broken_premise=1  unproved_assumption=9

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` | grant `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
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
| `blocked` | 1 |
| `compared` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 10 |
| `open_premises` | 9 |
| `tested_domain` | 9 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  by consistency_graph  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=5042782719043955443215984187167782847/332306998946228968225951765070086144 dimensionless (~15.175072))  by consistency_graph  [assumptions=22, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=0]
