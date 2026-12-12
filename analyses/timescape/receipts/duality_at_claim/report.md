# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-f9c45c507c2314cf94fbb5d7f73e4b0c27bc1399a98ce026b62eb335566f7f06`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `204a17abea2be3ae233c045f51a8bba956deb9467499b20f2ce93a8bc84296c2`
- Inputs SHA-256: `461023a07f2ea3008f39cc6abb225ec9642ae7380b002d9e90b212e143c1cd5f`
- Body SHA-256: `e56aa019b57182fb9b7d1c54d3d06ffa0ac240a2a08ab894761fd7e14109e89e`

## Experiment `duality_at_claim`

Theory `timescape`.
Published fit `lane_timescape`.
Unfixed coordinates `H_bare`, `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `timescape  fixed_slice`
- fixed `F = 0.675`
- unprobed `M_B, H_bare, delay`
- unused `F, H_bare, M_B, delay`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=21, dropped_assumptions=3, candidate_assumptions=6, price=28
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=28  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=4  met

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
| `tested_domain` | 1 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=2]
