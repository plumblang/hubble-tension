# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-7abebc1735cc8cd3cbd966423dc943330fd5a383df46ae331b44c73829b1c96c`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `d3ba3046308d0b0f7008f89061e5162c6c373659a6451c07cb5d0838c7be5f7e`
- Inputs SHA-256: `0acd661fa5eeb8ead3947e27f94414cddd1709d30561c8c3a4a6c1574ef2f2d5`
- Body SHA-256: `72205e8ce260a0127b6286b19241db075cbc85ea159a50e9166b9c8f11a51159`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=5, price=22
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
