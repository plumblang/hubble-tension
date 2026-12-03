# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-742c7ccb0d46817ff0bd4bc19172b188d79bb5126194d1b5329f479f5c028ffe`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `d5d3ea0b556532d5362e3790989bd7d8cf3a93482b9f138163e120fc2c1ba49f`
- Inputs SHA-256: `f137a7e104b4ca74b3c618aed528d5cf537031e185557812f22785ad21a046a2`
- Body SHA-256: `036e5c63280cf9ecb52dc7758c6e1ffc056d1c4a33f504b21a5bca720877a3d5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=10, candidate_assumptions=5, price=42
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
