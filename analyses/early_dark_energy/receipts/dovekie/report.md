# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-a835fe1161a81a9c31c8ae77f044fdcb5515a126e8d1c0e248fd573c71e41c81`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `d27d085e112c53860eaf9da73eb35cf2a37a08d4340e5129f0cee3219a06b453`
- Inputs SHA-256: `b970709c16f70c8718872d909c57c67e0d0aa3f24e6b64a467cb9b8c1d863895`
- Body SHA-256: `96b3f855536d4599ece567812c92c8a10d5896f38c520cb8be27e39ad8f312f5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=13, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
