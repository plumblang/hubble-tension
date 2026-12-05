# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-2f2e1663b515a22a7561a3440481d396ca4d3a43715b005a4efb53b8634d3c28`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `d8d96731ae6af117d5dc09a688bc389c290a5dc8a9125f669071457d08704dd2`
- Inputs SHA-256: `2323ab45530b45c0779ef75e220a63e0de7fcda1b9702c80cbd11ab73551482e`
- Body SHA-256: `39db95ed54198ee2d38ff2c67d464b0b00f3cd4874df968b5a0b209f26c60a1a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=2, candidate_assumptions=16, price=31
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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
