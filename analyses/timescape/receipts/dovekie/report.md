# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-77995fd2f1cc305f6957ee7ccb1e4b68ed9d2f74edbb7e256abe83a6c5aac402`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `9c1172179142f9b8a60d5200d479310f1ca6c85a17d7c7465383f88336ac7c7d`
- Inputs SHA-256: `62ad1cee7af6e464be9598ad323f9a569d77b56c500814b50a9e8b84f8c05f0d`
- Body SHA-256: `961494ea9227e28054c6d80e6dd811326342ffe7a5019029490c8fa32240ff00`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=14, dropped_assumptions=10, candidate_assumptions=5, price=27
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7593936580811419/281474976710656, 3796968297139269/140737488355328] (~[26.979082, 26.979082]))  [assumptions=5, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
