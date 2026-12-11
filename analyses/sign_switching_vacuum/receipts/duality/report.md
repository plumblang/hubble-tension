# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-7554f3e96bfa09dea8b78f1c794055c6530212e16129af98e0313e0953183358`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `b64e76294f5dc786815fa85cb681023b1a2351bc221643927b60e23fdb0c1847`
- Inputs SHA-256: `14fb6dba210218146d80554a90fe35632ea1598b5676b5d69d9090fc46809ad1`
- Body SHA-256: `4516d3e0637c0b931a82039d6b8f567e7dad94561feb4623669e4f7ce507a0eb`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=97, dropped_assumptions=2, candidate_assumptions=11, price=106
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, mass_coordinate, zt
- Unsatisfied Conditioning: regime.template_near_fiducial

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=7, ontology=2]
