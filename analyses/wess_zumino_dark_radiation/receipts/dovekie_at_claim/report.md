# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-6d6de338cf9c2de006ac6f411e93b0cea53ddffa1da48ceec8308eab410f7d82`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `a47d41e6afc88d23ca163f45f791325f9908106be933b59630be7afee5e65a05`
- Inputs SHA-256: `0ec74814aef5053d1f7385b30673f8d91a2a7a6f64592d4d340389bcc86a8988`
- Body SHA-256: `6a4907195ce251b38d265e41092151ec3a3335f70b2c700fac4857595e125ee6`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=28, dropped_assumptions=6, candidate_assumptions=7, price=35
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=2]
