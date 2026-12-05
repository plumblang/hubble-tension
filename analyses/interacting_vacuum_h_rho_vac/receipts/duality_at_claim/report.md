# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-bb8494ff9474e7ceec6ae73d7493cb5f7cd037fb33e0c6821aee1c05084211b8`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `c0332cd77b527aa487d155bcd728a05827fd3d62b62a38c38ccfae3bc8680bed`
- Inputs SHA-256: `a2b3a44dff79f0bef63ccd8a8200f9a72229e21f0d260244aafda378fb514c57`
- Body SHA-256: `4a2a082dee3bdad3f92590264258bd7b19ac750debfc25cac2cde6146dcf3458`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=194, dropped_assumptions=2, candidate_assumptions=14, price=202
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, beta, delay, little_h
- Unsatisfied Conditioning: regime.template_near_fiducial
- Fixed Parameters: `b = 0.02237`, `bc = 0.14237`, `beta = 0.2`, `little_h = 0.6732`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=14, ontology=2]
