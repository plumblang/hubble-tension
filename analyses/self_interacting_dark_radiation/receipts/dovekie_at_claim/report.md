# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-b3a1b68a23c8a35f2ea0be97a1767beea4b70d338954edecdadfb04da64fe9ec`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `439964507c46c209000f8def6203e172154d730544e80d0f2d6c70f258b04c5b`
- Inputs SHA-256: `a080186b6d579ac7ff75a6576b3ca459b0c6242640cc903d3ebf277ad11c5fd3`
- Body SHA-256: `92a317674b55bdc179d75c93ebe232e726fa0732e49f8b3340df87de94493bba`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=11, dropped_assumptions=6, candidate_assumptions=6, price=18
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
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7548421124512963/281474976710656, 7548421124514867/281474976710656] (~[26.817379, 26.817379]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
