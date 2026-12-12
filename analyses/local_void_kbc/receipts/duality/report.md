# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-fcafb57e49c7e37324852574ff796f5ad79510898915cd8167364004ef2abbd7`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `a2e5fd210855e2023c8b30df7ed270c0c92ec2a015b4abfc47bcec4e8245c5f1`
- Inputs SHA-256: `a8352140fa3b58107c99519219a51571c0d3ecb8e7e0199767fb5dc9c02fb905`
- Body SHA-256: `ae1a60ca1a919088fd82d3aa8aaf332f8e5c6dc970de5178e2a8f465b63b0853`

## Experiment `duality`

Theory `local_void_kbc`.
Unfixed coordinates `external`, `radius`, `strength`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `local_void_kbc  declared_domain`
- unprobed `radius, strength, external`
- unused `external, radius, strength`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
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
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
