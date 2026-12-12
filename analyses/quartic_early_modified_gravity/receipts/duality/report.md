# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-54e6f7995f4af82fa00c75c7bda51e2922b1ee854fe12f4470a158429ae7f9ba`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `37b2bbcaa77bba2e97aafbe416df877a2945d177e3293534237fa4e58f7fb4d8`
- Inputs SHA-256: `86c160952d428c931393b765d21fdb84686e8e2887727120c5509330484d23ea`
- Body SHA-256: `cc296f513ba135c76b7b7e9d2db13775430b8357ca77a9e326190c73125ac2a7`

## Experiment `duality`

Theory `quartic_early_modified_gravity`.
Unfixed coordinates `b`, `cdm`, `initial_coupling`, `initial_field`, `little_h`, `log_potential_scale`, `neutrino_mass`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `quartic_early_modified_gravity  declared_domain`
- unprobed `little_h, b, cdm, neutrino_mass, initial_field, initial_coupling, log_potential_scale`
- unused `b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=12, dropped_assumptions=3, candidate_assumptions=2, price=22
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=22  exceeded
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
