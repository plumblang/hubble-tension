# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-cc60bc754b3e28e3fa5b228e47b8ba3304947ce5aed087882d40b344e500ccad`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `8be40837f98a85485a631e3c37a9cf1502b886cc8450ce05a97783f2cdfcec80`
- Inputs SHA-256: `ea679dabb8313c267f457719cfd097f694487c7e399c172261655855ab6b0f5f`
- Body SHA-256: `70c5d0b60d8c4e5f81f0a7592b0ebf979e904e0ac60801ee13af4d77af7d1a52`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=31, dropped_assumptions=6, candidate_assumptions=5, price=39
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
