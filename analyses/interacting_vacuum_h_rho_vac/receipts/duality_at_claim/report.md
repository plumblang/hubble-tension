# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-b592440312d3aaaac083511c5d51dbac3bfbb93b1aad49d437209f5ff37491ab`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `6a296558a3f67eeec6b3c0f43d9e652b026313eea34cf01192fd3bc428e9e69e`
- Inputs SHA-256: `8e45ec12f6963f9e66167aeb4b3c81f0681d175721e0ecf7ec1976da422b704d`
- Body SHA-256: `480256770367a06f89b079c1fafaff195c2fe4864491a67b95928bff3adc0a54`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=193, dropped_assumptions=0, candidate_assumptions=6, price=199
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
