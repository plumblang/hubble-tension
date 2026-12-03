# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-b3a2965e3b1b7f57369a28fe84ba1763f095d7bf3d6e97f68c07c9164aa03b84`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `4d6cff826778ad6020496200dba5473418c2dad330f2df57e9275ea7e6cbced8`
- Inputs SHA-256: `b8fc7903c098965fa39deca3e5880edfb4931ba6e5883b133fdbfafe4bfc004d`
- Body SHA-256: `286fa98e6bf4fc97718ad36f5c8154c25818cea90672eef58e778e316c38facb`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=10, candidate_assumptions=5, price=19
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
