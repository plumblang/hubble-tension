# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-09c4a1df0969a6f5da38957306060a3aa65ecdf5311baed0f8a6d99794e97691`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `3f8ca75ef5e64bc0bfee76fe3cc7200ff1834f3c29fdd2d7aa3a4cc0e7e5a931`
- Inputs SHA-256: `f444bbaa7ce9dff1e3fca6655620758602ee108e7b50a35a037ff24dcef73a39`
- Body SHA-256: `1000560986456c1887347ff50cc00be293ec49bb1618344b9cf01cb962ffb893`

## Experiment `duality`

Theory `early_dark_energy`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `f_c`, `little_h`, `log_zc`, `theta_i`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `early_dark_energy  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, f_c, log_zc, theta_i`
- unused `f_c, log_zc, theta_i`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=1, candidate_assumptions=12, price=14
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=14  exceeded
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
