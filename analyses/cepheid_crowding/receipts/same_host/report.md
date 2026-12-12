# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-6235de70afaffe378c753d78b5d626488186e60694a9f983ac6adbcc11817ee7`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `4e3a485f9ce8b75f2f6325746a881fdb76495c8510f83b83ac34c2af513ead84`
- Inputs SHA-256: `2b71fa17f555b2bbbb48b4a9fca17ac2eca0aa6806998b7c40c0df7601169652`
- Body SHA-256: `0c02d6102dd89e5baccf29d907cf91d7a6575ea0df084b2c9287a25e4c978aa4`

## Experiment `same_host`

Theory `cepheid_crowding`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `fraction`, `little_h`, `sigma8`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `cepheid_crowding  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, sigma8, fraction`
- unused `fraction, sigma8`
- missing premises `calibration.n4258_only, regime.paired_stellar_reduction`
- premises `open=1`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=5, price=7
- Study admission `within_limits`
  - std.cosmology.same_host  price <= 12  actual=7  met
  - std.cosmology.same_host  free_parameters <= 4  actual=2  met

## Open Goals

2 open: broken_premise=1  unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | grant `calibration.n4258_only`, `regime.paired_stellar_reduction` through a reviewed prediction or rule for `cchp_r24_ceph_minus_trgb` |
| `unproved_assumption` | `regime.paired_stellar_reduction` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 0 |
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 0 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=0]
