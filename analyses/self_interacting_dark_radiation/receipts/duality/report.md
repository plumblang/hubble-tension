# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-f992bc570238b2f1ee60da2e3d7c738d2537d07dd3a36c99a515a0500c12037c`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `bb53aed96fb85dce8f6db1ba0c8ee9c1f9a49bb7b31f29120c66bd788da0e02d`
- Inputs SHA-256: `fbe53cb83fcba1567de37d080eca69660394ab0e886a9c59410251eb313c26f4`
- Body SHA-256: `428b56f1539bb3b7913c30a2bfe2245df2c6cf5c67a5756611356a47a54a4e46`

## Experiment `duality`

Theory `self_interacting_dark_radiation`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `fluid_neff`, `little_h`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `self_interacting_dark_radiation  declared_domain`
- unprobed `little_h, b, M_B, delay, fluid_neff, cdm`
- unused `cdm, fluid_neff`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=7, dropped_assumptions=2, candidate_assumptions=14, price=12
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=12  met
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
