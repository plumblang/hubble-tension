# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-0e62b0a92b43517e05703a8f1e76ac874b34199f757c98459be849ad4ebe6334`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `fed746bba602899ee215c3afcd59672bde1c95625478129313eb8e4e9c89a221`
- Inputs SHA-256: `7c1c5cbb5b52016026be957d9e64795c1a9ec6f569ecace02aee02652289d00d`
- Body SHA-256: `f6b7fbeb6862ec2713660e86d497906068d995ffff2e4418b23b9d7970dd3ed9`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=14, dropped_assumptions=10, candidate_assumptions=5, price=27
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.r22_kinematic_q0j0

## Open Goals

4 open: broken_premise=2  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 11 |
| `open_premises` | 2 |
| `tested_domain` | 3 |

Open premises: `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7593936580811419/281474976710656, 1898484145285841/70368744177664] (~[26.979082, 26.979082]))  [assumptions=5, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
