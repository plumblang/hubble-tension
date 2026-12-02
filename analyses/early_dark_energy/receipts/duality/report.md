# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-6f772beabe69ddb3588a40c144fbbf4ba2ba1fecd8b863e58acd4a89db77c9b6`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `a711a39582b7a257cb597ba45701130b462dc42bfa012b2e0ccc072f82c048be`
- Inputs SHA-256: `159b3fb243476fe99c11721d4ad68f5f1d86441d109c684fe8588d842fc39373`
- Body SHA-256: `51f4d9f964d13f52b7ad32748187236f0a33ad4df4b26b7acf6381f28aabf939`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=13
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
