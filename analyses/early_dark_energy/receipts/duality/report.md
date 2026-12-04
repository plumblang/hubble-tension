# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-80ed5ee8414aed8b8b0ea6e6a12748f2219210a60e81f37750430e26e9ad85ab`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `50bb074869861b3c036744459d69d32b506216f7e487383012500a912b5c280c`
- Inputs SHA-256: `6f88addf865793134fd4349673a3d6b478fd566c00c22cf2649328757f2ee72b`
- Body SHA-256: `09db4b45a03bba9c1df9c1800fa126b63c4bed5d29bfd7012b90af205044b91a`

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
