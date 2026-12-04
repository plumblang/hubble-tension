# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-964ccc94786c997f875b373386bb82ee8b357f2d6482d63d39c39693fb3a0723`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `697b6c3708811f74366555275502c6891a3c5f5448ab6c7c1d18589617ee692b`
- Inputs SHA-256: `930296705fe3c145de72d836834bc348b7bb445e569b5bbaab603a3c75e6348b`
- Body SHA-256: `2062a2ef493ef16facdc1e9a06912d39db11889506cb47ff605984bf01d0de32`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=10, candidate_assumptions=13, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=14, ontology=1]
