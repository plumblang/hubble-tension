# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-1703bbc1c9506f469757189512e66db1701960a427c76855c275ee9d66c23bc3`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `86a3b0bd7f213a99dac07516af3223204f7c9a94505d67263503b4412340d153`
- Inputs SHA-256: `8f6829f08b125f0f5dd3e91fd8904b551e67b55fe72b121cae48f1d08d426868`
- Body SHA-256: `3a39a19630c481607221c7d6c0c0d5667357a2dae38cb30223f1853323304610`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=14, dropped_assumptions=9, candidate_assumptions=5, price=26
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
