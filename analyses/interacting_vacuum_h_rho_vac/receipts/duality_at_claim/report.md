# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-0d5537706c3c401d60fbf3025759b3d41cc625d23579664df59a8fb2efd73758`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `443d0b7d197365e4b3170d9788467222dbbc22ebcc03bd9643768b68153bbede`
- Inputs SHA-256: `04dc5a4626a5455e7094c3a4044d1ca29c42e0f0ce35e867487d3cc996da1454`
- Body SHA-256: `dc4ed0ff18881d6dde4886e525ac0a9d6aa3151ea1220fdb5c59dc19419d66cb`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=197, dropped_assumptions=0, candidate_assumptions=6, price=199
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
