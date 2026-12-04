# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-9de9149fc437559bdfbc3f9f157b2f7f88ed2c43ce22354b6c9247667e258c0d`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `75141d14e3c4957917734ef4cf3ce53425d5e6daa9140a62dea38ae42e17a230`
- Inputs SHA-256: `9441b305780913e72544f33b56b04addf6e9342b33c479ee5cf78492bf0af9eb`
- Body SHA-256: `7ada9a2c954331d9c5555e805a955f6e919d438f662a1e6651c4828922672d74`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=32, dropped_assumptions=1, candidate_assumptions=8, price=34
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02279`, `bc = 0.14199`, `little_h = 0.6993`, `pmf = 9.6e-16 T`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
