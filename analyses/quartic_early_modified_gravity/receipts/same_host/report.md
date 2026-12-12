# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-94326a722fb0c44f5b887ad86753276cec5542b3dad80115f005ba80002b60dd`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `1848aab04b9b3cafe0a8fbae19f57c562cfb76cdfdef3446f91ababb42efbf1e`
- Inputs SHA-256: `4b60ee0a0719137f1b1631066059143f539308818dc7e86d20bc966b02329db2`
- Body SHA-256: `9a52654a34e2ca59f9ce9268ef9d0b1c7458005357a329541f1800ae07b2dea6`

## Experiment `same_host`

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
- missing premises `calibration.n4258_only, regime.paired_stellar_reduction`
- premises `open=1`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=12, dropped_assumptions=2, candidate_assumptions=2, price=21
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=21  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=7  exceeded

## Open Goals

2 open: broken_premise=1  unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | grant `calibration.n4258_only`, `regime.paired_stellar_reduction` through a reviewed prediction or rule for `cchp_r24_ceph_minus_trgb` |
| `unproved_assumption` | `regime.paired_stellar_reduction` | `regime` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 0 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
