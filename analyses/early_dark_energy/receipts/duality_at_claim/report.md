# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-f2f3641d77c23f54c094e3d9b9642988f50b5054857e8c24decb36f9ad8e33c8`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `12d546ebfb6065fe55d34f944baff8fb36dc584b4992bc3d8bc0063bd70cc660`
- Inputs SHA-256: `922f0bb1272a6805b5fdf496a6f77a31bf24a0787f2ab2505e4c391d985f3ff7`
- Body SHA-256: `29913ef2a736f0659428e3251c5d6931dc84d48314938d8a2354458ef2c5017d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=0, candidate_assumptions=1, price=16
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
