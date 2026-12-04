# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-bbe9885eecbd47ab02e4da5048a0ae1a259e97dfac0d519adfa797cf5f265e58`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `013d29f8a67fcf88281526209d328e5ff95b97050e6d846a032bb03e4c5b9017`
- Inputs SHA-256: `c5c2b68395d4797147567eda16998a6e381bf623705e506c2871e5f68d1c671e`
- Body SHA-256: `627467063a84de43d61d68cd63b125718920a802822a686fbdd5406ff50a83bc`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=5, price=22
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=14, ontology=1]
