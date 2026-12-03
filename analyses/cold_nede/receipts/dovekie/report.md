# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-4c3e37b8569eb5f73a44cbf64d0b88df30a141450babf1d624c9b40535bab948`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `90f402b4bdc7c380942db0b41c65cd5b2c6c016b685b68f9d5b9736b9afd5b2f`
- Inputs SHA-256: `d09a71189137dcfae0e6dc520eb6ea5945735cfe95b6f3ec6bac5fc9eabba371`
- Body SHA-256: `ef6ed657db8cb5ccc1d4aa3a76a5f577a3c8869e62ce3d67b5f4f13cbfd22690`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=6, candidate_assumptions=6, price=24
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718271/281474976710656, 6563353599720075/281474976710656] (~[23.317716, 23.317716]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
