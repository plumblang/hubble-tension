# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-cd37ade37ba1dab64c4f9bd0862720c015de31428d87fde646489414a2bddf08`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `27188f5e2b4607bedd0fea8cd7d7e63ee5988f0b81914648984a1d0ebcf54652`
- Inputs SHA-256: `f39bc89989865d51bcfaf4288b73277d625bcaa2c39f50fe21f8ae6b6ac4c373`
- Body SHA-256: `c4d8c262ca9c662f239a5551e5177750b4a7a21c41115b6692ae1f0f546694fe`

## Experiment `bbn`

Theory `cold_nede`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `f_nede`, `little_h`, `log_mass`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `cold_nede  declared_domain`
- profiled `b in [0.0214, 0.0234]`
- unprobed `little_h, bc, M_B, delay, f_nede, log_mass`
- witness `verified assignment in std.cosmology.bbn::global_joint`
- verified `b = 14/625`
- unused `f_nede, log_mass`
- premises `open=2`
- baseline `flat_lcdm_background  no_active_readers`
- readers `f_nede  []`
- readers `log_mass  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=3, numeric_literals=15, dropped_assumptions=1, candidate_assumptions=13, price=19
- Study admission `rejected`
  - std.cosmology.bbn  price <= 12  actual=19  exceeded
  - std.cosmology.bbn  free_parameters <= 4  actual=3  met

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 3 |
| `open_premises` | 2 |
| `tested_domain` | 3 |

Open premises: `regime.bbn_equivalent_radiation`, `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=1677037606537181339547341675460332178365/1361129467683753853853498429727072845824 dimensionless (~1.232093))  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  by consistency_graph  [assumptions=6, ontology=1]
