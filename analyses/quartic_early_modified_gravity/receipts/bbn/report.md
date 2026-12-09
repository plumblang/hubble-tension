# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-f4e71efbaf9ede96917ce9289ed0002c4dc357e11992ae2082ec4f86c16b0cf8`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `1f6eab9c01ad68739aa8ed18ab112268480e0928827b6c5fac84d1a9bc3e16dd`
- Inputs SHA-256: `22361c3e8c09bceb5547542ef1ec133f8a6114d496ccdac00d01a8e2789423ac`
- Body SHA-256: `12f087d152f9cfa3c27210235c97ed2bd96255a9136120dbb40c6279f915ee7b`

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

  - std.cosmology.bbn::deuterium     BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.bbn::helium        BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
