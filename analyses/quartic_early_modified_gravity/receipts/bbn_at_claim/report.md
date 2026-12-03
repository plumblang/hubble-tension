# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-187b439bf55208fadb948bc12395c437ed907024093a959f0bbe3777e78a680b`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `96d5a447a894231df65eb0f98d2399bb74b8c3ce81d9b8735530abeeb5cc14ce`
- Inputs SHA-256: `6e8b806d90ae6ae842a0271b75b48cf3152db5e5ec6464522501abd2451b9fe1`
- Body SHA-256: `410354b97fc1f104cec37166165510dfe88c18c39ae32a6823732d965eaed96d`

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
