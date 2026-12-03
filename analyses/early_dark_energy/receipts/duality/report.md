# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-99623b3c059686f83f0cea0b02c414df7821c49048161ec885040493e8f4370d`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `5b86b2711ed4fa8f62b71f112cac09ac150569bf64cca54598de11192bbb560d`
- Inputs SHA-256: `25b40f7cf02b3822fc0a45bef646705605ac72f3f9ac23e30017c6e6a50f95da`
- Body SHA-256: `aa651940317ee98ff1e23096eacef10faf6891b2ad6a32f58e000b6e1ffe7f00`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=13
- Also: `vacuous`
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
