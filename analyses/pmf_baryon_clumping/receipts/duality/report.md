# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-4c22fdfb665865341b500f4fc91197c15e6dfefbbce5cb9ae3fca89b51afa742`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `8c19355c2b0892bbc8294997886da105a9d63e7b678d5bba81620ca49cfc3726`
- Inputs SHA-256: `66449d5d1fbab62d43c84e0e73c84962a978fc366529ae43f7a481f9c5fdc295`
- Body SHA-256: `016c4cec974dca95599aa76863ea910fe66fdbd7639c024405ebb82f4c1d9941`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=32, dropped_assumptions=1, candidate_assumptions=8, price=34
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
