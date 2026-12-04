# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-9a233b273092faaee6eba20ead9a06afc8cbf32489adfc44f8b1b656e9525a22`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `d23b5c8f2a1fd5815685c5b8a43d7b083e0281463c6e3934e95cfd20b2c03131`
- Inputs SHA-256: `e65e4ec9fc96f37e5c4b1b5d59672ec9e67bba60502fa8a7c407bbf707a2bde7`
- Body SHA-256: `59679bcd92a1135106ce14233481260efed4aaa31cae0fb718926ad53caaad87`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=14, price=20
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
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6542332078357881/281474976710656, 6542332078359693/281474976710656] (~[23.243033, 23.243033]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
