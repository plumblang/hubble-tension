# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-67776b324877be83a9051b06801f333f0a308bc6316c73b400fa51240a41f35c`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `4632d61a2e9404115b5cc1b4e20ca515a951865600a79d152f1d4b0fb7557167`
- Inputs SHA-256: `7d5f5df4c50a541af89abc3815aa7fbb5b3d937a877fb7c5a49027e04560abf9`
- Body SHA-256: `1ae564435ec0e7b9277af490c075b949ba74b5f41023c1ed292cc35b47a8900b`

## Experiment `duality`

Theory `late_w0wa_prior`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `w0`, `wa_fraction`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_w0wa_prior  declared_domain`
- unprobed `little_h, b, M_B, delay, w0, wa_fraction, cdm`
- unused `M_B, b, cdm, delay, little_h, w0, wa_fraction`
- missing premises `regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=10, dropped_assumptions=2, candidate_assumptions=12, price=19
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=19  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=7  exceeded

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 4 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=2]
