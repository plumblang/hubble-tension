# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-a04888c9a58e0dbf8997f595005adba5a17353375f30031b408849c04a5950dd`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `51f9b368db6900823e907fba9f06966132f1d4ef8457d197412d8a92b23dee04`
- Inputs SHA-256: `1ff16d4858f989e2cf978737cceaa08ae282ff2f2090becf54b7324cee57f97f`
- Body SHA-256: `9da505ceb03c6432db8cda6f5e48cc9330d1f3a2dab8a3827db5c9011dbce19e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=6, candidate_assumptions=6, price=24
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
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718271/281474976710656, 6563353599720075/281474976710656] (~[23.317716, 23.317716]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
