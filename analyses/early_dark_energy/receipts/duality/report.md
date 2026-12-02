# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-9f4800345ae1f8d3f985c623617ad7a59da9a5fff70872c2a53ff25ef4cda1ac`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `fb1e8488827cf751499bfa041cc39adff825c5f42247c0cdfa76baa7418e57b1`
- Inputs SHA-256: `00cdff56ce18c9994436e0416470d31554192e31850ff9a60984e41a5fcba04e`
- Body SHA-256: `80a4b510376a92d2db6efe0c03717e766b9f69f52cb213ea403397031b96ba83`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=0, candidate_assumptions=1, price=11
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
