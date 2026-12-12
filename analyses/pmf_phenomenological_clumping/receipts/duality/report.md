# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-798e43c337f19dd7456127790ef28ed0cd8cf8e41671fa13dba73de8f508154d`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `a7804203a343ed879e0a2e9c9f28484088e30b69870de9df62055acab4157e61`
- Inputs SHA-256: `f877a7ffe5c0b3296047fd96d6af759a1c448c650e46de5f07a07bca132123d2`
- Body SHA-256: `b8fe1b2d52f928834a21cc20655ef54ff78f8c1b9315da6734e37f252cadcd73`

## Experiment `duality`

Theory `pmf_phenomenological_clumping`.
Unfixed coordinates `M_B`, `b`, `cdm`, `clumping`, `delay`, `little_h`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_phenomenological_clumping  declared_domain`
- unprobed `little_h, b, cdm, clumping, M_B, delay`
- unused `M_B, b, cdm, clumping, delay, little_h`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=11, price=20
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=20  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=6  exceeded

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
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
