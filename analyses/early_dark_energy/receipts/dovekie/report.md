# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-5a79f315466ff4430a732bbbcb51ca63fbfb6ad48d1446afbd5a5bb5fcbc4ec6`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `7ed2d24aaeb3bb020edf87faf8dc91392610703e2d2be9e2fb55fb315df333a5`
- Inputs SHA-256: `ca5320981a7f7ed0c92aac7b489c5aaad3a207ab3e153de4d60871141d02a046`
- Body SHA-256: `dab98cbcd857fcf6a98f7aecccf0c9ae287ad03de2d17b4fd64943c95ba9f296`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=8, dropped_assumptions=6, candidate_assumptions=5, price=18
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[477117224879449579409/18446744073709551616, 238558612439786164169/9223372036854775808] (~[25.864577, 25.864577]))  [assumptions=19, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
