# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-d8ab21342ed4034789af07f18169210f2cbacc03082e6d7b76edd3b0d961ba51`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `cdc328f6068e0441d8055c13088af3fc1e8ad1170fbe6260a3607927495c7457`
- Inputs SHA-256: `ab5b8cccecf358670e11151c1bbf55b7253dc018e940854a95a1124c888f4bab`
- Body SHA-256: `de6b19186ca4f07a99452ccca8451e3d73cedd98d9911fac266890a8e6d0a91f`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=4, price=6
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: calibration.n4258_only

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

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=8, ontology=1]
