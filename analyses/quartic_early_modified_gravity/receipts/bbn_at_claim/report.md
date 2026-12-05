# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-ac0f869cb259bf86155efe01c421f7d256510915ff72f2d25322a4e9ba02528a`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `444b751d9cb23be5a90fa1b8095e01c1c3349de767d19d1c00406533c6d96155`
- Inputs SHA-256: `39943c424fed79f34a217841058b8d51fa971d66000fd4a015799ba238257b44`
- Body SHA-256: `a56cd58e9aa54f3afcc6878ae1df3efba7864841418da098819e3f100ce85c70`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=5, candidate_assumptions=16, price=34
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
