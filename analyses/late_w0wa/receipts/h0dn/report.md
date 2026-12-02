# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-193d5240061f6ae7feedb7df46c2f6da644266a0ecfee6ab87d30a2a5cb1e681`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `bab1f34482e7f9e7e9a267da4caf1e7022b10227e31637a4cb59996e6f612e42`
- Inputs SHA-256: `bcca4ab639d42584779f5686311176d648f95c93cb991f2e4e812e86602d893d`
- Body SHA-256: `668ed7559daf17cc09d23c037f93655b42d5eaef483c9865bdc715c73dc25ec5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=8, price=27
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=15, ontology=2]
