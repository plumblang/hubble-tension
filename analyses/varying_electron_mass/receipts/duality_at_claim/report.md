# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-a0844ed7444bb1afcb76527713e7f6cfedb3e2805f278a5e36362a32b5aa03a4`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `1f26bb1ed9fecd1bef5b395f420d47ee7d8a2972bdcf8e08ed202728af8aa511`
- Inputs SHA-256: `df94da96d9c9e3076f754b4c12d61f0005840e4ca3ab5af8c9da02a467e41bf9`
- Body SHA-256: `8c343f4f30b4b5ca33c8cf03fb3fcbd35343a47ac73563d04033af13e7379404`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
