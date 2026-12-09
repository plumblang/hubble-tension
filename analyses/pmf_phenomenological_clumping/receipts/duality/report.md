# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-362691af2d67cd0a61048c1b3de3aa0d8dceb5ebdb378c0dbb6e6eb75bef2b61`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `0e73a578cc9eb074457c3e937f0ce335145ead407d6d5ed1b762f6a97b7c75bc`
- Inputs SHA-256: `026b74953d3f74eee827d4c8f5cca6c56d0e3461d3fcdf2456fa7829db524fd9`
- Body SHA-256: `f0913c2e0353e8811e2c0ba00f1811fdd206c5304d482154b50e168d1904f889`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=11, price=20
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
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
