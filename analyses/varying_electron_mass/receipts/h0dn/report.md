# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-5158a1807a15829196bfd3cfaf2d52e02b7e0a22671dd615a9f9a2bbcb5f9b17`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `8a8f853b12d011bb8c31c698fc47bcfec73ea2ab8bd148736b5447031a5a3ddb`
- Inputs SHA-256: `451000c0fb7b1db47ca79b41a6a41ec43a69b9f4b22d104ba8be26860219e135`
- Body SHA-256: `f575a0971ffb727e5dd38b14d7993286983da31cf243e4ba488169c6c64d69d6`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=6, dropped_assumptions=10, candidate_assumptions=5, price=18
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
