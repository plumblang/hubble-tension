# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-9684d92b0fc71332cfbcc4a4dd2b2559f97d607ffafe4d45bd0b89b934ff7da0`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `0c9b74b73878b4caac973550358266223159e4ac5bce54f855db7d715a1e00e1`
- Inputs SHA-256: `0babb0055211f653f8beebd2b197b4dcb26cec82d265fe84eb4010c8ad593ae5`
- Body SHA-256: `32ef4f08471f80eab720900b9dc67e38ffdbfb173cab9408a111eeb6a5442aaa`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=11, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
