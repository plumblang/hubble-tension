# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-346ad18509dea284b2b170f7e3361877a8e00a0b97f2eaec8b355fe4e0ac09fb`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `272dca0f92aaab78ef266fa14e7d1a23f442d578860a20132c45faa8ee350131`
- Inputs SHA-256: `1b73023f497676c3dcdf78e4857d5caf67cc7c013150978bec06aa128ba4871e`
- Body SHA-256: `db77f5ec6094ebb4b08ee2b895e72c4e6d66c26cf1f42e264b84e5effe0646c6`

## Experiment `duality_at_claim`

Theory `late_g_transition`.
Unfixed coordinates `M_B`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_g_transition  fixed_slice`
- fixed `little_h = 0.6736`
- fixed `om = 0.3153`
- fixed `prior_g = 0.88`
- unprobed `M_B`
- unused `M_B, little_h, om, prior_g`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=4, price=9
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=9  met
  - std.cosmology.duality  free_parameters <= 4  actual=4  met

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` | `RegimeApproximation` | — |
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
| `open_premises` | 3 |
| `tested_domain` | 3 |

Open premises: `regime.cand.chandrasekhar_luminosity`, `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
