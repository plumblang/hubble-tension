# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-9351f51ead71bb8388496a48f74c37ffabc3e7fcfde827c2592b18dc836d43fc`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `546f0ab4c8bffa9ad29bc6e8e9bb0ce03f64121916722a9d6c78199d9d84463e`
- Inputs SHA-256: `8fa2dc8cdd828a465efc0d0fce9dc69a741c480d0b50fccd437185e670c4eafb`
- Body SHA-256: `c8ee4eb60e329557a54facc2cbaf9afc2ad8e911d3da933c048fd9f79fc64757`

## Experiment `h0dn_at_claim`

Theory `cepheid_crowding`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `sigma8`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `cepheid_crowding  fixed_slice`
- fixed `fraction = 1`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `M_B, delay, sigma8`
- unused `fraction, sigma8`
- missing premises `regime.h0dn_flow_cosmography, stat.h0dn_gls, stat.h0dn_range_projection`
- premises `open=9`
- Results are conditional on the recorded premises and apply to this fixed slice only.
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
| `tested_domain` | 13 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  by consistency_graph  [assumptions=14, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=5042782719043955443215984187167782847/332306998946228968225951765070086144 dimensionless (~15.175072))  by consistency_graph  [assumptions=25, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=0]
