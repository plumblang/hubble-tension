# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-0aa0a0a612d8fbe52f9366c70104ae443ee6fce8d299e0eb66a03a2750fa96d4`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `ac5d1d1679667f832fa44e068f3e7c173207934dcfd7b23dbe8ed89114584cee`
- Inputs SHA-256: `a9007a75c4b25c778d569ac18b88d3a324f5eac3933fc4c20012836e808b1ce8`
- Body SHA-256: `cbe9aa6e0ccd193529232bd325baef4f5b15e9fec28047d43c37ff8002f613c7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=10, candidate_assumptions=6, price=19
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=14, ontology=1]
