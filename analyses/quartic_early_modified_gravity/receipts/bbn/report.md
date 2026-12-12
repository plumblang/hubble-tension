# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-9d69406cd8d6e5e7291469b1682ce9586b368337fd4e5b94949a1f7418baa276`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `e9a28b799dbf58a681135bddb2def3315376b92f94c94ad223c1ea3818fdd4a0`
- Inputs SHA-256: `b06c45a10ece9e9b6977105ea236c90be16e7f3f0fd42624b8dcb3ee73f2395d`
- Body SHA-256: `6fd06a3e1ef9f119bcbe393cc5762adfa304419b3318d0138515e0bca2cb1069`

## Experiment `bbn`

Theory `quartic_early_modified_gravity`.
Unfixed coordinates `b`, `cdm`, `initial_coupling`, `initial_field`, `little_h`, `log_potential_scale`, `neutrino_mass`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `quartic_early_modified_gravity  declared_domain`
- unprobed `little_h, b, cdm, neutrino_mass, initial_field, initial_coupling, log_potential_scale`
- unused `b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass`
- missing premises `calibration.primordial_deuterium_fit, calibration.primordial_helium_fit`
- premises `open=0`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=12, dropped_assumptions=5, candidate_assumptions=2, price=24
- Study admission `rejected`
  - std.cosmology.bbn  price <= 12  actual=24  exceeded
  - std.cosmology.bbn  free_parameters <= 4  actual=7  exceeded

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
