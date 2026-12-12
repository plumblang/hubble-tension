# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-a34eee1fb73f02e4efce9c3e29a9b3d9a2d5966706755a4d0eb28f6537d21083`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `44c552a7a57eaad7f911e96ec2a7c67a8c8ad887d39baf4e2b300005366e905f`
- Inputs SHA-256: `6296d73c5df658cb71df113e508f10cad4b0b26839589d0ea2a36841b36e0519`
- Body SHA-256: `51f022316cd9b11a43919a6bab925205e84ae0ffee186ee2e007105e0387bd0e`

## Experiment `duality`

Theory `wess_zumino_dark_radiation`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `log_zt`, `n_ir`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `wess_zumino_dark_radiation  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, n_ir, log_zt`
- unused `log_zt, n_ir`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=28  exceeded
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
| `postulates` | 3 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=3]
