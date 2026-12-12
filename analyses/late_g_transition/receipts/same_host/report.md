# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-47dc6317746c95321c73d00d4012cc750830943ae0cbbf78d14f22fc11b51750`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `b41bec2d97f43f562451fb4cb8c86e1f1d1729f8c1e4e1f10635369dae6e17e7`
- Inputs SHA-256: `32f5a4cfd2ab1f0dabb90d84dd10694123816e13b340bc64cc47c38b1af41896`
- Body SHA-256: `a4f2c6280b39ec7fbf147f5e9d6d6716e3d36a1dc87138bef2ec3d2bc3f30fc0`

## Experiment `same_host`

Theory `late_g_transition`.
Unfixed coordinates `M_B`, `little_h`, `om`, `prior_g`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_g_transition  declared_domain`
- unprobed `little_h, om, prior_g, M_B`
- unused `M_B, little_h, om, prior_g`
- missing premises `calibration.n4258_only, regime.paired_stellar_reduction`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=2, dropped_assumptions=2, candidate_assumptions=4, price=8
- Study admission `within_limits`
  - std.cosmology.same_host  price <= 12  actual=8  met
  - std.cosmology.same_host  free_parameters <= 4  actual=4  met

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | grant `calibration.n4258_only`, `regime.paired_stellar_reduction` through a reviewed prediction or rule for `cchp_r24_ceph_minus_trgb` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` | `RegimeApproximation` | — |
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
| `postulates` | 1 |
| `empirical_floor` | 5 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.cand.chandrasekhar_luminosity`, `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=1]
