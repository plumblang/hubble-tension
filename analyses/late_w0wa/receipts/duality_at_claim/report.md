# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-f49a38d81104e22f9f2123c7ad41625d803e768fb64ca9064c8981897fc4d149`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `1bb73ff19219af5a2e813276bd2d8fafe96c83a6e97f786d3fa850411e879260`
- Inputs SHA-256: `a473c0cdaaaf8d0ea8d82d8cbe456175c3fe7239d80d7adaa5a2e5bcfb2c5511`
- Body SHA-256: `956035d27d74ae967bd337fe7d70ff21bf4cbedcf16010ab361d9155eb1b8d86`

## Experiment `duality_at_claim`

Theory `late_w0wa_at_claim`.
Published fit `desi_cpl`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_w0wa_at_claim  declared_domain`
- singletons `b = 0.02223616255`
- singletons `bc = 0.14127932985`
- singletons `little_h = 0.6751241299`
- singletons `w0 = -0.841069645`
- singletons `wa = -0.6038280614`
- unprobed `M_B, delay`
- unused `M_B, delay`
- missing premises `regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=23, price=20
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=20  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=2  met

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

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
| `empirical_floor` | 4 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=2]
