# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-3b6fe0f39a78de9b5c7725e00244ec47653917ea329bfb97ae2d9c72f1516c2a`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `cffe5b085cd338ac916f469465291c96b4a9a8fe8c2a4ee84d5faa19161424a0`
- Inputs SHA-256: `52d051cc6c784975b2cd3180f5c243a69e53f95da898c82917947c6cc3a8e578`
- Body SHA-256: `d867c0cdb378ee5e333c67cb0c3532dd5826093b376c2e40adf8cdbe4988de8f`

## Experiment `duality_at_claim`

Theory `compensated_lambda_ltb_at_claim`.
Published fit `camarena_p3`.
Unfixed coordinates `M_B`, `b`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `compensated_lambda_ltb_at_claim  declared_domain`
- singletons `boundary_redshift = 0.1501731157`
- singletons `central_contrast = -0.0439483394`
- singletons `little_h = 0.684`
- unprobed `b, M_B, delay`
- unused `M_B, b, delay`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=21, dropped_assumptions=2, candidate_assumptions=14, price=26
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=26  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=3  met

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
