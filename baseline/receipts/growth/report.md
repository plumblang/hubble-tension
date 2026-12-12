# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-8654020ce17b218f18496a19c435cea70e84a4bbc1724566fa4e34fc839a9db8`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `61d5cf76de563afaf9aaae7bd7bb4add2b4503a98665c1cf1b739e4789781957`
- Inputs SHA-256: `0d209f3d531161511ab63823c36d9bad6e40c21e6793b8c9e066a4b529ea1162`
- Body SHA-256: `8b1d117213bb1fa42271a0192c384dea941e665b4fed513de5fa58dbef41719e`

## Experiment `growth`

Theory `baseline_growth`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `sigma8`.

## Audit Summary

- Status: `consistent`
- Next Action: `review_assumptions`
- empirical `agreement`
- scope `complete`
- surplus `no_added_parameters`
- domain `baseline_growth  declared_domain`
- profiled `bc in [0.13, 0.15]`
- profiled `little_h in [0.6, 0.8]`
- profiled `sigma8 in [0.7, 0.88]`
- unprobed `b, M_B, delay`
- witness `verified assignment in std.cosmology.growth::global_joint`
- verified `bc = 7/50`
- verified `little_h = 7/10`
- verified `sigma8 = 79/100`
- premises `open=3`
- baseline `flat_lcdm_growth  no_added_parameters`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=0
- Study admission `within_limits`
  - std.cosmology.growth  price <= 12  actual=0  met
  - std.cosmology.growth  free_parameters <= 4  actual=0  met

## Open Goals

3 open: unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.s8_reduction` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.shapefit_response` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.velocity_index` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 0 |
| `empirical_floor` | 1 |
| `open_premises` | 3 |
| `tested_domain` | 9 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=403787561138589470794118327780757786605/170141183460469231731687303715884105728 dimensionless (~2.37325))  by consistency_graph  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=2047383357520010876098925015692123536703125/3823412674723664575474477089103347623919616 dimensionless (~0.535486))  by consistency_graph  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  by consistency_graph  [assumptions=5, ontology=0]
