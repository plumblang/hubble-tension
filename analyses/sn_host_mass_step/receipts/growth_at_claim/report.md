# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-da93b62faa185c0eba9963aa3de51c770ed56c5e26a82e2b5eac55d1bf49bee4`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `631aa2abcd7e34b8836906794a1e6dc82b4f68f3deb70f45415f15005f06fbe0`
- Inputs SHA-256: `7cc2c39f5010d576a7914e2deccc5e0b12e109eceff8d8a2ba99dd32bca92b15`
- Body SHA-256: `4dc2ac04c207fda8f931238b6d7bdcca05dc438205878f95d785a5122af456e2`

## Experiment `growth_at_claim`

Theory `sn_host_mass_step_growth`.
Published fit `sn_host_mass_step`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `sigma8`.

## Audit Summary

- Status: `consistent`
- Next Action: `review_assumptions`
- empirical `agreement`
- scope `complete`
- surplus `no_added_parameters`
- domain `sn_host_mass_step_growth  fixed_slice`
- fixed `little_h = 0.73264`
- profiled `bc in [0.13, 0.15]`
- profiled `sigma8 in [0.7, 0.88]`
- unprobed `b, M_B, delay`
- witness `verified assignment in std.cosmology.growth::global_joint`
- verified `bc = 3/20`
- verified `little_h = 4579/6250`
- verified `sigma8 = 230528949262758487880039936/282454859398560096721027625`
- premises `open=3`
- baseline `flat_lcdm_growth  no_added_parameters`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=1, price=0
- Study admission `within_limits`
  - std.cosmology.growth  price <= 12  actual=0  met
  - std.cosmology.growth  free_parameters <= 4  actual=0  met

## Open Goals

3 open: unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.s8_reduction` | `regime` | — |
| `unproved_assumption` | `regime.shapefit_response` | `regime` | — |
| `unproved_assumption` | `regime.velocity_index` | `regime` | — |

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
| `empirical_floor` | 2 |
| `open_premises` | 3 |
| `tested_domain` | 9 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=155584057443345718507006646457208101219/680564733841876926926749214863536422912 dimensionless (~0.22861))  by consistency_graph  [assumptions=14, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=5221189319305855788838500992410399110421875/7646825349447329150948954178206695247839232 dimensionless (~0.682792))  by consistency_graph  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=1849490791442230111223189547130241792515625/1605653654294204866190571715630682028430589952 dimensionless (~0.001152))  by consistency_graph  [assumptions=6, ontology=0]
