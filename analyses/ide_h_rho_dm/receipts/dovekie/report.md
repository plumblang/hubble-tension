# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-8a7cb41a4a56aa3f0b2ac1024796a7d3224774fef97e18af55131110b5c16106`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `27b20e40e836fc6657f913587a0b0eebdc7faf1e6bef01d03626e00ebf05fded`
- Inputs SHA-256: `929d151a7510ddb2de39eab7c70e26406d17bb2c4f4b93cef82e7abf2a932ae7`
- Body SHA-256: `6df21613b02f6fae8d7f58ce77a54adf03d757e74b879ef1e9c89c44a6ad3b28`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=82, dropped_assumptions=10, candidate_assumptions=10, price=99
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.ide_late_dust` | `RegimeApproximation` | — |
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
| `open_premises` | 4 |
| `tested_domain` | 6 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.ide_late_dust`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[909153520840851/35184372088832, 7273228166726929/281474976710656] (~[25.839697, 25.839697]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=12, ontology=1]
