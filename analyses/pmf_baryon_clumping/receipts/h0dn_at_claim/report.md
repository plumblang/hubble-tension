# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-4377cd2cc0f0f9527e23925995204697b38eebff9c34ca126f3ad40cc8b8e526`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `be601ba6607fc7e03ebef957d07b8250fdef61ae2ede78a20ba7fe2341b8a0c2`
- Inputs SHA-256: `be8d187367f2ceadb7a3fcae8db8adb6c7159531c3dbe51b0dbb7d0345dfb5e8`
- Body SHA-256: `b3ac781609be030547ac6f910eea892afff6386da47a1eaf2e5470436c17bb4a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=35, dropped_assumptions=10, candidate_assumptions=5, price=45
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
