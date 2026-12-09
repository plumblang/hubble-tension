# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-dcf9b057ada024c107b49c7ef1d14953440e59540e5f556c44d51f4cc65c0267`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `3847be862ada91b8ebd71d49b23a16c1dc42990d185fa0bee0e072ab4bd24119`
- Inputs SHA-256: `65b46d80f6a5e570edf038ec5cdfa3c35b9c1664b13d101f05e5ffc51d91d530`
- Body SHA-256: `1f833c3d3b5390bf41317221c14f168cd41522de8c475dceb589eaeb4f814dac`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=193, dropped_assumptions=2, candidate_assumptions=14, price=201
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, beta, delay, little_h
- Unsatisfied Conditioning: regime.template_near_fiducial

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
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
| `empirical_floor` | 5 |
| `open_premises` | 3 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
