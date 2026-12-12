# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-c00fb10e06b2a3d9b94bd39ed10b3197aff6b2a55a732706ef11878fe346e1e5`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `8c5a1e6d170c7067d3f03550f1bc1d3e64b5baa1af7e77d5557bd718d2d4a3a1`
- Inputs SHA-256: `67f362da56868954dfc9829c5c06f97a7f86705b1e0dc1f1d4896f80e58cd456`
- Body SHA-256: `09957d10b3cf66f516ad47ea434c3c5897d03cb30f586a0b005f34fc85950a7b`

## Experiment `bbn_at_claim`

Theory `quartic_early_modified_gravity_at_claim`.
Published fit `world_cup_emg_a`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `quartic_early_modified_gravity_at_claim  declared_domain`
- singletons `b = 0.02249288`
- singletons `cdm = 0.1221721`
- singletons `initial_coupling = 0.01403294`
- singletons `initial_field = 0.3522756`
- singletons `little_h = 0.6963271`
- singletons `log_potential_scale = 2.530718`
- singletons `neutrino_mass = 0.001031264 eV`
- unprobed `M_B, delay`
- unused `M_B, delay`
- missing premises `calibration.primordial_deuterium_fit, calibration.primordial_helium_fit`
- premises `open=0`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=27, dropped_assumptions=5, candidate_assumptions=16, price=34
- Study admission `rejected`
  - std.cosmology.bbn  price <= 12  actual=34  exceeded
  - std.cosmology.bbn  free_parameters <= 4  actual=2  met

## Open Goals

2 open: broken_premise=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.bbn::deuterium / cooke_2018_dh` | `calibration.primordial_deuterium_fit` | grant `calibration.primordial_deuterium_fit` through a reviewed prediction or rule for `cooke_2018_dh` |
| `broken_premise` | `std.cosmology.bbn::helium / aver_2021_yp` | `calibration.primordial_helium_fit` | grant `calibration.primordial_helium_fit` through a reviewed prediction or rule for `aver_2021_yp` |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 3 |
| `open_premises` | 0 |
| `tested_domain` | 0 |

## Findings

  - std.cosmology.bbn::deuterium     BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  by consistency_graph  [assumptions=3, ontology=1]
  - std.cosmology.bbn::helium        BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  by consistency_graph  [assumptions=3, ontology=1]
