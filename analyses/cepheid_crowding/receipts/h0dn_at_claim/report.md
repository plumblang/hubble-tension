# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-50eb9bce4d0e2ee1b3a6bc6023d21c5aba2687de28aa9443de315e2310cf90dc`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `bba8514aec93614814a6e3103ee04ab4917e7569a4222de62c7d63eff0864772`
- Inputs SHA-256: `1bcea7d930eeb251beb3beb14e78876bc51645967169afb3a5a5690265ea4c47`
- Body SHA-256: `a737619ab4e4ae48cd3342536f2bc6c2e4c3d6d8355809d9265cd1c210f3ab36`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=3, candidate_assumptions=5, price=8
- Unsatisfied Conditioning: stat.h0dn_gls
- Fixed Parameters: `fraction = 1`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=258774114694169660315130571326281813351/10633823966279326983230456482242756608 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=322738094018841270614277388897341775499/21267647932558653966460912964485513216 dimensionless (~15.175072))  [assumptions=25, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=9, ontology=0]
