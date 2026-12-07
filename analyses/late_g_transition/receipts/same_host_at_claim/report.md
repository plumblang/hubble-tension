# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-e069e36baa623871f5d5d26b3adc4a1225015da6f5eea7cd3aacf70202c47fa7`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `535f06a2ecf19f5cb6138cb40173316b1795295b6f61580c295c1c3fd9169f93`
- Inputs SHA-256: `834dd5d715d3c43ca26fb00fbfdfa10583402d85bc6443245bb8039ccdbed2b8`
- Body SHA-256: `49c6640cef5db41e4cbd336573ec0946071d8adba3823944927c279438d24ad1`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=4, price=6
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: calibration.n4258_only
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | supply a reviewed bridge granting `calibration.n4258_only`, `regime.paired_stellar_reduction` for `cchp_r24_ceph_minus_trgb` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` |  | `regime.cand.chandrasekhar_luminosity` (regime_approximation) is not discharged: Standardized SN Ia luminosity scales as the Chandrasekhar mass, G_eff^(-3/2). |
| `unproved_assumption` | `regime.paired_stellar_reduction` |  | `regime.paired_stellar_reduction` (regime_approximation) is not discharged:  |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

- Assumptions: 0 discharged, 1 postulates, 5 calibration floor, 2 burn-down targets, 3 tested domain

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=11, ontology=1]
