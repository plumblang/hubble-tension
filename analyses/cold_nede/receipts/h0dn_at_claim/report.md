# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-805c4e82974a0492d8eb0b238f59c88e783cf71f18f036787a1ad0c3a095e0ad`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `76c50629010739dc6fe5901ef608dab1b0fa6bedb72290993b999dfb72109c1b`
- Inputs SHA-256: `a440a08083ba92b48d11d860bfcf0fb7e95bdfca40fb646b4d0da9a4fdd4dccb`
- Body SHA-256: `4ef9d9f3c124fc5b7f883336fcd035a1b0f7383dfcb13b8a971db47c2eb32743`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=10, candidate_assumptions=6, price=27
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=18, ontology=1]
