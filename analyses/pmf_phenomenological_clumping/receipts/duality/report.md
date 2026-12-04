# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-6bba9001b875bc4b27c80370287372f91d002dc6afe95da8e0b8a8a9d1a639b9`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `df0680b9e2f2b4aacee3c61943b8396fde53614550741e2a7aa1838a75b98b44`
- Inputs SHA-256: `0d8b9f9afc33b53e2e94dc9b9eb009e80774c6fa29939a6f81ebfa3fd0a5c688`
- Body SHA-256: `8d8aea2d4e9d56c000f69d776562e3f2d6e927ad4bb1ed48477778424f3033ca`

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
