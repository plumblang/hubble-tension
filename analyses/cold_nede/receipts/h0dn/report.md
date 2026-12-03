# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-8ad09fb355177236871e0cfb5fabd3809caf6df7101d77df685d281303c3c042`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `adc539be601e90614c0e867740e7f312f0e2e52be3d086e4d82da77d23452416`
- Inputs SHA-256: `07edde62514fff9d2ae5967a4d76f2b96f567b0f21ca94a216b47d8875870331`
- Body SHA-256: `ccde8d0578a2da402cf77bf1bce50851b07ebd160188b8f66e146beda14ecfdd`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=10, candidate_assumptions=6, price=27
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
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
