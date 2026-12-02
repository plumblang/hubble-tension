# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-efce55fd87a081b255380366efaafa819222e4badbc3273bc315732d5da20eec`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `9796f61ba6a8ff7d7f807488647deee3d8a58b5722ecbefa81990d15d232afe2`
- Inputs SHA-256: `b9e6660c28e55d071d58059cd88352b16c53624ecffa0d10a092980ceb032d5d`
- Body SHA-256: `279af4d442d6069ed5ade84c381a3fbf905d17cdbac2961b06be1769e8a6f0c4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=12, dropped_assumptions=10, candidate_assumptions=5, price=22
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
