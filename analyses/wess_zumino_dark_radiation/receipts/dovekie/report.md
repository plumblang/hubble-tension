# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-5b6f699cdf34d0134276215ac007b4155d878fe91edf20adb831a5be9010327f`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `7cfff17045bbf3948b57f408ca122b019cd17208a4e2ff5dd4477ed4ddbdffe5`
- Inputs SHA-256: `9ad9deae4f7a0317b9e1ee99306dc473c106e7a5cbc8ba2af7604773f06ff3e7`
- Body SHA-256: `38e839c1fd2448ed2ad7f2096574377bc550e6e9de28ba0b0b5db72a9a864f23`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=6, candidate_assumptions=7, price=32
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718271/281474976710656, 6563353599720075/281474976710656] (~[23.317716, 23.317716]))  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=2]
