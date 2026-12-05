# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-c58ca81cde1b0f12d400930d58832746637c1fc5f0d5b8e98cdb9a65e26ee9c5`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `14a47dbe75d2b576566c785b4a75c4a1f2ec515cebf6feee139c860ac59a5f5c`
- Inputs SHA-256: `4e6ff5c3aa0e73e7b2e6712ce8689a1807ae7c0cdc61429ec40954a78aa4f5c3`
- Body SHA-256: `4fefdb9b51592391fd6b61963409595e432597af52f2714653c4e1571f7b6a77`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=194, dropped_assumptions=2, candidate_assumptions=14, price=202
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, beta, delay, little_h
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
