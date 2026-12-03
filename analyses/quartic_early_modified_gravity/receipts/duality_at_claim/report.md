# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-d8dc39ec8345ec43068dc1eba468b84b0735b03fb29632e7270d9450fd7f46df`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `2b1d9a2c5d6ad95301943ae570eb3af4853f7e12c58d5a05d355e26365f5fa87`
- Inputs SHA-256: `85de6e900bbd265cb58765c6522fe55cc4a89c5cefadd3df382bdf60a5f88d46`
- Body SHA-256: `bdf049a323266901d3bfcd47b58e21c9e816109dab345951f3a8f84ac7d89549`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=0, candidate_assumptions=1, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
