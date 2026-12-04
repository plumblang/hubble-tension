# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-615447ee3057b0caa15c49b35baa02e978dc1e761213cad18ce0032469bea8e2`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `4f36e1bed20a30f8f187c847334336160fb715ba032aa3a19a13d098de4981d8`
- Inputs SHA-256: `879223b73e33982ccb9f5dcfd5736910cd2c488923210e589d455fc571b2df10`
- Body SHA-256: `5c91603bb054f0d250cbb39f5bbd3d6ed8de26f177e04b0457b613af37ad450e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=10, candidate_assumptions=5, price=42
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02279`, `bc = 0.14199`, `little_h = 0.6993`, `pmf = 9.6e-16 T`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=17, ontology=1]
