# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-266b35c63124e351d1d415da3025226ffaa90f6ac2cb991f21424ec7dec573b0`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `0d9ac85684632c5fc76fe6075fdc82948a2eeeda161da4177c6d377d3d3c6860`
- Inputs SHA-256: `6989d6393e6d2ac4596268d304cccbf0524fb14e7f3e541f7a3f518208991fa0`
- Body SHA-256: `e87d8ba2d607bd76b348c52492701d5baf1a85ca78f3ed72b576c631d1b9a0ad`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=11, dropped_assumptions=10, candidate_assumptions=6, price=21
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
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
