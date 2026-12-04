# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-26220c45c626a27b8e94e7da4199ca3f4dedd8f8ff3eae02518588207b4924e9`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `3a2b8ebb5bf38159b38eb79aa3d455c22c210e702a524cdfc055825b0c64e295`
- Inputs SHA-256: `f558afac2d7c9e8317109b72027c48b93edd46a5bdf298db1a6f40e8da66585f`
- Body SHA-256: `6c2a0a86a190965b489282c60a4a108c05b597d303d2f5cb859577bba9a39408`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=97, dropped_assumptions=0, candidate_assumptions=3, price=104
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, mass_coordinate, zt
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=7, ontology=2]
