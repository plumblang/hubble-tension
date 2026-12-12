# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-22b2d0681e0b83a35500d85c0469ebcb595a02d7ab7602f486a11254ac94ddcc`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `b3eb4680fd8cb16f620cb2b9edc9918f42f6f77c77280d2ab9a6adea3100b577`
- Inputs SHA-256: `fc1e6ce269a8df4aca6c20fc4490415fc60c48bc14099f7ae05ce78e043924ab`
- Body SHA-256: `4c23b4b7b34276266939843ffa010dfd17f2dd1c152c9655b07d9640dbc899dc`

## Experiment `duality`

Theory `baseline_lcdm`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`.

## Audit Summary

- Status: `consistent`
- Next Action: `review_assumptions`
- empirical `agreement`
- scope `complete`
- surplus `no_added_parameters`
- domain `baseline_lcdm  declared_domain`
- unprobed `little_h, b, bc, M_B, delay`
- premises `open=2`
- baseline `flat_lcdm_duality  no_added_parameters`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=0, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=6, price=2
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=2  met
  - std.cosmology.duality  free_parameters <= 4  actual=0  met

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  by consistency_graph  [assumptions=5, ontology=1]
