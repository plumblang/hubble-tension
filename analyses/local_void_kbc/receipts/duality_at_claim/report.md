# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-d841461f257c0115a5648288bf1cbe917779e55d53bc95a9d188f35c68305f85`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `d9a7492f9075ad3903668c70d2adedfebe3e73fb8eafdc438f58c854d0e24db5`
- Inputs SHA-256: `6f0d330481c75aaed720ad802e8d40ce27da36a28c0183aebf280f8f4c2669ad`
- Body SHA-256: `7fe13dfd1dcb0760d3b6b96ae629af0489fe9d6d1cb534747bab21ba835d507b`

## Experiment `duality_at_claim`

Theory `local_void_kbc`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `local_void_kbc  fixed_point`
- fixed `external = 0.055`
- fixed `radius = 228.2 Mpc`
- fixed `strength = 0.0000376`
- unused `external, radius, strength`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to this point only.
- Complexity free_parameters=3, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=1, price=11
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=11  met
  - std.cosmology.duality  free_parameters <= 4  actual=3  met

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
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
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 3 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
