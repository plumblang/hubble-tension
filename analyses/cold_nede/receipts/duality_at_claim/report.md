# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-e1f76a81deda8057706bb39f9c3e86630e13189a0985edf1f8d1d6b96df7071f`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `801a2eb3935000b3fcd552a17551d620bec28ec51d0d7d4ba22e29ba339ee837`
- Inputs SHA-256: `92780856a8821dc7a9b9b590dfc584ca83ff7e43ec832624a233ebf498a1882a`
- Body SHA-256: `207191baf04d596cc2733e99f9043c9bc2e64548aef0ca221bb2981e4f6a0028`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=2, candidate_assumptions=13, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=11, ontology=2]
