# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-f81785d15f402f2821fab9ac38c12111330d139c8ad90f74d5c8c10533dc5e44`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `aae9590109fb72fccf03487c8d965a08b32bb9de60dc4424323d8dae01f7f66b`
- Inputs SHA-256: `425545c87294ea4f4294d66a70c92d4fcfc0ea3fe16e47b1a23a7f2d1329a92d`
- Body SHA-256: `f276cde805905fe59f13546cf05a199bf716ac39efd40a7c7abc9d93936a0023`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=23, price=20
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.template_near_fiducial

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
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
| `empirical_floor` | 4 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
