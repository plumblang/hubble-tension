# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-b93dd169dc80a7778e6a9df71040227a9cb80516300d8fbaf8ebc502766384e4`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `853a632c86760faee7eb19aa5d54ff289e522189f64e2371cb9c598a6b416d80`
- Inputs SHA-256: `ca607065d9985d3a94dbb6af8ae3679ba03d99d7f0c822c6aa2a172c3bd35e4c`
- Body SHA-256: `b8c285ce113ef3eb7dc4484a201dd1b81a6fe55c1681c0cecb4fdaeae8437fb0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=10, candidate_assumptions=5, price=21
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
