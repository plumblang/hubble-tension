# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-57900de0021bcecd2bbd9fe09b34f3cac49d2cb5c3b7ea9ba968c3790f53ea78`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `d13264286fbf461a995bec77ddf0237fff9aad4560eaaeb5fe7ab38ac50df4ee`
- Inputs SHA-256: `dd0aa2d3046e4d8b42babe98fcf9132ef6f40cf8832c26f34ac3b0cea5f536f0`
- Body SHA-256: `caa73d4f498ebdc39543ad5c23b805d3ee9652c63afe3e2dd6a169ed8260ac6c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=8, numeric_literals=10, dropped_assumptions=8, candidate_assumptions=13, price=26
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[5887111552340707/281474976710656, 1471777888085575/70368744177664] (~[20.915222, 20.915222]))  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=14, ontology=2]
