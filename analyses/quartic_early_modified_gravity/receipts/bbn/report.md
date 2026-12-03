# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-5fa0f23bd8b09ed4d46ccb9734b87c31d107fc6797d3fa7b8acddd9b84e08bb5`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `b375e00e3aaafadb70a3655bda5b10f2935aa8da29e870af9ac82a7bc06f06a2`
- Inputs SHA-256: `d17909dbbf48692a4be24bf870a972867509b5ed575397499ddaa24cd9bc8437`
- Body SHA-256: `936fbbd714d14229a6d2d134d907c17043b36d1e0d141833413d7888dfb43e90`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=5, candidate_assumptions=1, price=25
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.bbn::deuterium     BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.bbn::helium        BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
