# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-46a0f348b426589d4a4f0a757d4253c14db3871eb46127366a5a3451561dab20`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `44a5f5d6585bba304b57282550fbf73b1f6b74544a2f5c07d470eec466a1d38f`
- Inputs SHA-256: `d5f879c32de2e24f2ce1318b5376a2d8b506deaff9fcd4f2f1f5449d3f89dd81`
- Body SHA-256: `2abc90c21ff3761b9dc0c623448c3806925594f219059f678d8bb12ceabae3e7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=7, dropped_assumptions=6, candidate_assumptions=6, price=16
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6541514019168811/281474976710656, 1635378504792655/70368744177664] (~[23.240126, 23.240126]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
