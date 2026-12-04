# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-f3e14fa7d6debb963ab286300f38120b5b2cc39ec9034a5aabb6048f242b0798`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `734dba2ea4e3f4caf4e982e2659125ce45f09bca838cfa21f0f566fa63f560df`
- Inputs SHA-256: `5e0aeca3de16c57f4f0fdf1cb022f0fa292723cb83827304ef6451f488a09b90`
- Body SHA-256: `6cfcfe588de01417139f67d255b0d1ac820eec47d49f9e883d407126a3de895a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=100, dropped_assumptions=5, candidate_assumptions=23, price=107
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2.hi=5762520008528586042736038533767762079503/2722258935367507707706996859454145691648 dimensionless (~2.116816))  [assumptions=17, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=16, ontology=2]
