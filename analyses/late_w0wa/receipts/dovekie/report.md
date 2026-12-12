# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-6332cf9315607e6a712ed5df4a50ca13b20317f98f555c08198e0e97226835e3`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `b9d0eb99a758d535736423acf09315f1dafc58b155d13eef936c79db6b5d69c8`
- Inputs SHA-256: `4fe112255004032f49b2a6a9e8f07bec67c1753569b5a99fc37919d561a77159`
- Body SHA-256: `a5e1a9e6a40cfb6d2972d967a63d03b8851d9dd6b3fb9e098b0938cf01d35dc2`

## Experiment `dovekie`

Theory `late_w0wa_prior_dovekie`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `des_offset`, `little_h`, `w0`, `wa_fraction`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_w0wa_prior_dovekie  declared_domain`
- profiled `b in [0.005, 0.1]`
- profiled `cdm in [0.001, 0.99]`
- profiled `des_offset in [-1 mag, 1 mag]`
- profiled `little_h in [0.2, 1]`
- profiled `w0 in [-3, 1]`
- profiled `wa_fraction in [0, 1]`
- unprobed `M_B, delay`
- unused `delay`
- missing premises `regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=8, numeric_literals=10, dropped_assumptions=8, candidate_assumptions=13, price=26
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=26  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=8  exceeded

## Open Goals

5 open: broken_premise=2  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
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
| `empirical_floor` | 13 |
| `open_premises` | 3 |
| `tested_domain` | 12 |

Open premises: `numeric.gl8_quadrature`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[5887111552340683/281474976710656, 2943555776170393/140737488355328] (~[20.915222, 20.915222]))  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=14, ontology=2]
