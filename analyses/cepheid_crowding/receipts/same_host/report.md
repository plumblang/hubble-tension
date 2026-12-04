# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-ae28c693fa0689d52735fa398dabd39faa5d45e6638d23358e8fafe8be80dcbb`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `5d2f6b24fc6f7815ca714722fc48278a5a621c781ce217f195cabc11125c0dfa`
- Inputs SHA-256: `eea28c4a971c411f10f4c3e6f25aa10dd2d481f958e69cd150c0a9e806bf6b5c`
- Body SHA-256: `2475472490046f4f216a05ebe2ddc762ee1692f5fc4613d09aa845643ac8f709`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
- Unsatisfied Conditioning: calibration.n4258_only

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=6, ontology=0]
