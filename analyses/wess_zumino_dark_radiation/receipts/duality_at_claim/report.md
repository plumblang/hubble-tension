# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-7ff21ee6fa6681ac1e1d09f1d325170320c564ba7113b82cdd231b5602b83e1c`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `e4de236826f401ae27483c5c0d2f8877023a0037d4810b45daac0f9336a93c01`
- Inputs SHA-256: `5e0b3a2aebe0177f2443b3214b9294935e9321b5704aed8641bf74b79a7558fd`
- Body SHA-256: `a3ed1f7b4d40b7bfe0be88d5d36efb4cf69400d9d052f6a4e3924a154c63b90d`

## Experiment `duality_at_claim`

Theory `wess_zumino_dark_radiation`.
Published fit `aloni_wzdr_d_plus`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `wess_zumino_dark_radiation  fixed_slice`
- fixed `b = 0.022718`
- fixed `bc = 0.151518`
- fixed `little_h = 0.714`
- fixed `log_zt = 4.27`
- fixed `n_ir = 0.59`
- unprobed `M_B, delay`
- unused `log_zt, n_ir`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to this fixed slice only.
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
| `tested_domain` | 5 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=3]
