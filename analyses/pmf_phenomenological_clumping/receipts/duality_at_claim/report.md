# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-84aa6c48fc3f3033d4796251c30d0038516fc82c8639391524ddbd33a70d140e`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `7e459904ece3bcc4c236703c58ecbfdd7275f5d45c3c971401413aacb27f5152`
- Inputs SHA-256: `ce659738e5e2cf7c05a24ed26d7d754e217c720a56c4c788c2f1f56c41977c7a`
- Body SHA-256: `aba7f2117f7a6151f73557c89f5348327b152fdfedc617fa8ba2a16dec2fe936`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=0, candidate_assumptions=1, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02270`, `cdm = 0.1216`, `clumping = 0.61`, `little_h = 0.7103`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
