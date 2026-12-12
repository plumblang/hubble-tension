# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-dd8bc79ba69db893bb83e40491853045be84f6274f8bd243f6896c24d1703433`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `594c476bd90b7f7aad630d0a546ccb55182ff18ef5b0f8eeb6ee2fc52894887e`
- Inputs SHA-256: `577d1fde171c02573473d4eaad175bd9b89ec19f7f9347a0b312a6a3a83a7de2`
- Body SHA-256: `4679e152837c9cea4127b11562092d10d85a57912dde6c1677b4a5ac228485f4`

## Experiment `duality`

Theory `interacting_vacuum_h_rho_vac`.
Unfixed coordinates `M_B`, `b`, `bc`, `beta`, `delay`, `little_h`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `interacting_vacuum_h_rho_vac  declared_domain`
- unprobed `little_h, b, M_B, delay, bc, beta`
- unused `M_B, b, bc, beta, delay, little_h`
- missing premises `regime.template_near_fiducial`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=6, numeric_literals=193, dropped_assumptions=2, candidate_assumptions=14, price=201
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=201  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=6  exceeded

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` | `regime` | — |
| `unproved_assumption` | `regime.stellar_clock` | `regime` | — |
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
| `empirical_floor` | 5 |
| `open_premises` | 3 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
