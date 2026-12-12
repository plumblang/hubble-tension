# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-e53b85f3646daabfcbdf8fca8d5d912cf8288e8212af8002078704ac17ddd83c`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `7c59784e7e802f0f8a4756266fc90bba7549efe067988887f057c2f5737751b5`
- Inputs SHA-256: `4a12298c11a65f37c4ef75295f844180c368ff8f9532623b30c390f4fa36d2cf`
- Body SHA-256: `c2bebadb28e66cd0b08862b301382cd5d31ae443265f982fd07b375ec24ba21e`

## Experiment `duality`

Theory `compensated_lambda_ltb`.
Unfixed coordinates `M_B`, `b`, `boundary_redshift`, `central_contrast`, `delay`, `little_h`, `matter_h2`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `compensated_lambda_ltb  declared_domain`
- unprobed `little_h, matter_h2, b, M_B, delay, central_contrast, boundary_redshift`
- unused `M_B, b, boundary_redshift, central_contrast, delay, little_h, matter_h2`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=7, dropped_assumptions=3, candidate_assumptions=8, price=17
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=17  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=7  exceeded

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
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
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
