# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-a80091faaf7975d4751102fb68f4bb465dfe1a33293c2362dc2f33a1de814e92`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `14aae10ecebc5a1d87b2a1e9de557b5ea8fffa8718d2d75e7a78c590d7145b02`
- Inputs SHA-256: `dfe4098331df4ef6cd9dcb99d23e99141e65a54f9bfda665fca10e713a8791d8`
- Body SHA-256: `6a06957ec44bbe1151fb3a714e079bf97c4096455e79979cee50cfc9a07dc300`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=10, candidate_assumptions=13, price=28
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
