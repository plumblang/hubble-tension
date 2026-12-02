# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-1f2c6b8590f05dc7603815275005f788c7815b18caa88b51b9c306683d95fa76`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `caa08461594f49b61ab742c10d88f01eff7e6165df9219f6965bdf79fdfa575b`
- Inputs SHA-256: `1874f5685cd46fa96b2f3d8ebcc5c7705c5f35047a6302c59092b8c14bf7f56e`
- Body SHA-256: `eb39af906717b212bb30732d5245e8ab906050914d2e673d4c735b356b00952c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=99, dropped_assumptions=7, candidate_assumptions=8, price=109
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNASSESSED(NoApplicableChecker)  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=13, ontology=2]
