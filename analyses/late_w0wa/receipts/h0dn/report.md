# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-8316e08072169c096df49fa14075b9d4e4d5d51545efe588545ccbb8e3782ab7`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `d8021f219f409f2764c1727d79831153c53c180b18218f773e6d0184a097deaa`
- Inputs SHA-256: `ecfa7b28ef64f2ddf5e7dfadb04147e7e46f299290c64fbba67a88645299a944`
- Body SHA-256: `476f594ed6ba0a1f5ed36ddfe5140af0442be52aabe7b67f4561fcd109afae40`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=9, price=27
- Also: `vacuous`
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
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=16, ontology=2]
