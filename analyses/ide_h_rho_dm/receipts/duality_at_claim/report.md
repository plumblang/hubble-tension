# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-2364952301692facbb98ef98ab115d19f6b6e14ce0e665c184db78ed4fd72095`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `f6cf078465243fa22495699299497300cc7d4d1fb1606322a3f41721dc0876f2`
- Inputs SHA-256: `77885690cc07bc983644641c095dee375dce8e7eaa3da943fb69ec85dbad0b72`
- Body SHA-256: `e39b3d15274ca6fe86afa01b7c4988bc06cc7ee889b766b2119e287c8afb4887`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=3, candidate_assumptions=9, price=91
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, delta0, little_h
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02236`, `cdm = 0.11722`, `delta0 = -0.00050`, `little_h = 0.6856`

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.cand.ide_late_dust` | `RegimeApproximation` | — |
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
| `tested_domain` | 4 |

Open premises: `regime.cand.ide_late_dust`, `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=11, ontology=2]
