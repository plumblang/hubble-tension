# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-14028ef459fdeb993bbfe0442e65a753fd20a9d4ce2d512af5caf605833ddc32`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `a47331b1030ccaaa3074b0d699ec5a4b4c6ee7d3a1fc9bc80293fa4672d11f24`
- Inputs SHA-256: `3e94a1f0d72f07cf37df50cd71d2e1145dfa009bf12fb02e231a2b65ccd4bec4`
- Body SHA-256: `113546d3a9b3a07b215b03b0166bf419e588e9a2df0a25e3ac19083da3d959ee`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=20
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
