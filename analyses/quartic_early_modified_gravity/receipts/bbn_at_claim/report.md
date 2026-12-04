# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-d1863d533425b17d4e2e5b093dd55956f01a7d009a00e9aa13de55343809b7d3`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `ed518116d1e48075442867db24cbcd2955866f2849a775bb739dc650acb0aed9`
- Inputs SHA-256: `f117e500a2f1c2ba704d91d2d0f771aa1f60732508c0706970217689024c6c7e`
- Body SHA-256: `e030a4f8ddbb43384320ceb8239b27eb8498230ba686cf18ead252ce6c2757c8`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=5, candidate_assumptions=1, price=34
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.bbn::deuterium     BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.bbn::helium        BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
