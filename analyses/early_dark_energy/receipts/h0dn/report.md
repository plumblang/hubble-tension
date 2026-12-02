# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-24e8b4c5020d957cc7594099b1fc2b1642adff5fff70db61bd2f1726f0416c5f`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `392f9b66d676e8936cf4572524d9c95c2e8ff2cf33dce7174b75756edf8bce96`
- Inputs SHA-256: `d967e460d3a0493ab9501cb6128115cb8b40be6f30ba7cb4a94dcf5204f79151`
- Body SHA-256: `a66e7d23f9e24d2638bde71c9cc57873421836e0603a8cfa0c14db6d63ac42f3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=5, price=23
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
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
