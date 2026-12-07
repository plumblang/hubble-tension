# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-32c2608bee56db83e5fbc2a23ac2a56ecb4975aca7b2e3622bc74a18ee90d559`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `d8205b4fb357f4e28851f8c01d3b76f64f4670d55e8075d637fe0049fbda54ab`
- Inputs SHA-256: `0a8f77edfce9acdcfcf13b5b6d515d20a9310c0613f14635e9cf201f8d3d9eb4`
- Body SHA-256: `b14c82ac82f0f5648f4e3e595d9ea360a2ad736ccd904fb1588c25a63eca58ec`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=5, candidate_assumptions=16, price=34
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit

## Open Goals

2 open: broken_premise=2

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.bbn::deuterium / cooke_2018_dh` | `calibration.primordial_deuterium_fit` | supply a reviewed bridge granting `calibration.primordial_deuterium_fit` for `cooke_2018_dh` |
| `broken_premise` | `std.cosmology.bbn::helium / aver_2021_yp` | `calibration.primordial_helium_fit` | supply a reviewed bridge granting `calibration.primordial_helium_fit` for `aver_2021_yp` |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

- Assumptions: 0 discharged, 1 postulates, 3 calibration floor, 0 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.bbn::deuterium     BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.bbn::helium        BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
