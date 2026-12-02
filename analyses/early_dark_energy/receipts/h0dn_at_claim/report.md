# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-cc0e1143d09740846f4a7fbb73b5df0204ceaa1d7388d28f3a02e51e0f3178ab`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `2b2fbacb76676dbb92b4fd01b2292b4a2442d41019e294b8407896f81db5c71b`
- Inputs SHA-256: `c1bb757650e5926b9c32bb93b7272321b206059ea0ca72e4a589ed23a759a37a`
- Body SHA-256: `99b3f774b42b7fc29cbd56f6d7e9ab636b020ff21249bbdee3ad60fe292b631d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=10, candidate_assumptions=5, price=24
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
