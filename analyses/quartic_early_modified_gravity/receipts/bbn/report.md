# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-a6b8b73b4c681efafb5a457640b34ec9f10d6d4755de47000d7c30d4a30eb3d5`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `ada06e84343b461e766e45ec8cbd3178de19a68ac4c7c0682b53cb3e47667f92`
- Inputs SHA-256: `17132b2b5890bec65c1f86fec622f07ca90f845d742dc22c89b829e0a048449c`
- Body SHA-256: `958e19718da7a0a33b5d199ce6e2a88c851d012ebe81e3fc05823548f1b4ebe8`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=5, candidate_assumptions=2, price=25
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
