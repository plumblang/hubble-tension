# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-83629b52bd617ae4f1e7e8362f5e26a461465fa10bfbac996a6c50996bce83aa`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `a47d41e6afc88d23ca163f45f791325f9908106be933b59630be7afee5e65a05`
- Inputs SHA-256: `263c81e57aecac39004533fa9d220a15e581002bca26ca2eb8bd1a14a0b790e3`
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
