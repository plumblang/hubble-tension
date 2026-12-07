# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-6a22264a6d1788ae777a4fb07e1d32e095822ceffa67d85b844c7003e8916e97`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `9df52259647df13c17d0a630688a2d77276188ab289720b15a0418b8da35f891`
- Inputs SHA-256: `273134239e7f779145027869138856f3186e9e56a2d882d42e3aab74033be3f6`
- Body SHA-256: `f6f403eac237fb25d5d548b91028a361ec86cfd223632b9f101d42a5b969e4e4`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=5, candidate_assumptions=2, price=25
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass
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
