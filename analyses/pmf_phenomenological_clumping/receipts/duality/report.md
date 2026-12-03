# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-c4d324b7d538db1b30be2fdd7681e39b3f5354afb15bab5de60abf6db563f10e`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `2e2c6bb0cce0452059288c1217e8d2e938381b824382dbc04d86b9107c2deb8d`
- Inputs SHA-256: `b58abbe0c85c3907ceecb0330454f4f9334116fc5e6c830923596278957ff69c`
- Body SHA-256: `9c8a5c2f85fe9509c15c968da55cab503f5dfa8455510f16366483a0f4cd9691`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=0, candidate_assumptions=1, price=17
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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
