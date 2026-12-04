# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-2135dc69a224097aaa9b53cb08d7b72ddcae1ce08016bace331dfaf4f44b5e38`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `87e8a845c94a30c874960b64d586fcd23eaa19ccddeba0a62fa2da7ffd2b56b6`
- Inputs SHA-256: `317ea42593511f1f21fe32aa882a24793dd182d95a750ba784222c93a43f7b92`
- Body SHA-256: `a46aefb5312bc52b0d1f320fb085c7e1345d83596dfa0151f424b5ea3e90b55f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=4, price=6
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: calibration.n4258_only

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=8, ontology=1]
