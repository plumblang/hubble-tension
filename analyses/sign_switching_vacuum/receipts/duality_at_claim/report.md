# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-d92aec747ff72ae131fee2bcb68f83646062962ccc76e20d065e21941e3b53c6`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `8359cf6f34f80f715c5c9f408388f2995de0a3199546034345b9ab3afe10688e`
- Inputs SHA-256: `fece447901a0305da547445893986f831e6c631b7128cb626f237373af16f784`
- Body SHA-256: `7c32eb0777cd7c3c8888818a4016cfd7cb718734d5fd7adc9fb51fec04003619`

## Experiment `duality_at_claim`

Theory `sign_switching_vacuum_at_claim`.
Published fit `sign_switching_vacuum`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `sign_switching_vacuum_at_claim  declared_domain`
- singletons `b = 0.02238001`
- singletons `cdm = 0.1190285`
- singletons `little_h = 0.6882524`
- singletons `mass_coordinate = 0.003143434 eV`
- singletons `zt = 3.447022`
- unprobed `M_B, delay`
- unused `M_B, delay`
- missing premises `regime.template_near_fiducial`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=99, dropped_assumptions=2, candidate_assumptions=23, price=103
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=103  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=2  met

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` | `RegimeApproximation` | — |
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
| `tested_domain` | 0 |

Open premises: `regime.cand.thermal_neutrinos`, `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=2]
