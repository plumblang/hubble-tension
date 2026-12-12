# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-e7a600ee5d762a0dbd0c17850d7d8280987f24f209062470167b20a797c68c6f`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `3240111df31546007623e2ad0f3bdea547485624feebbb93909b3d8b479431cf`
- Inputs SHA-256: `dfa4736193be03be05948d97db8ab72db907ff1ca5d0a5bbd483e1c5b6094a36`
- Body SHA-256: `bfcf585f4810a907385f9da55f3d3f13864391ec657e0dae10a4faae5a86de05`

## Experiment `duality_at_claim`

Theory `varying_electron_mass`.
Published fit `act_me`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `varying_electron_mass  fixed_slice`
- fixed `b = 0.02269756303`
- fixed `cdm = 0.1199036898`
- fixed `little_h = 0.6949951035`
- fixed `mass_ratio = 1.007901667`
- unprobed `M_B, delay`
- unused `cdm, mass_ratio`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=2, candidate_assumptions=13, price=15
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=15  exceeded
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
| `tested_domain` | 4 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
