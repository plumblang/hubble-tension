# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-1ab95cdebbae551f429c83c4768a36f452f67c3ffd451db0991fb532dfead962`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `fe1ef7e541c91a0c964bcbe46c9ca280af0344d6e0b11468fde4beeba70c36d5`
- Inputs SHA-256: `7ef121b11614a78bed2af8fb449830dbcff6f8feddc7467b86ae39564e2a83d6`
- Body SHA-256: `8093e2e9fdb11c9b5962dc454a95c79f39dd95201e0cab1d6b2019d7b0f1d135`

## Experiment `bbn_at_claim`

Theory `cold_nede`.
Published fit `cold_nede`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `cold_nede  fixed_slice`
- fixed `b = 0.02296635`
- fixed `bc = 0.15353455`
- fixed `f_nede = 0.1296225`
- fixed `little_h = 0.7146053`
- fixed `log_mass = 2.574423`
- unprobed `M_B, delay`
- witness `verified assignment in std.cosmology.bbn::global_joint`
- verified `b = 459327/20000000`
- verified `bc = 3070691/20000000`
- verified `f_nede = 51849/400000`
- verified `little_h = 7146053/10000000`
- verified `log_mass = 2574423/1000000`
- unused `f_nede, log_mass`
- premises `open=2`
- baseline `flat_lcdm_background  no_active_readers`
- readers `f_nede  []`
- readers `log_mass  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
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
| `tested_domain` | 15 |

Open premises: `regime.bbn_equivalent_radiation`, `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=464144877595969240508332691035020439811/85070591730234615865843651857942052864 dimensionless (~5.455997))  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=490868327573899280150577972966389107295/85070591730234615865843651857942052864 dimensionless (~5.770129))  by consistency_graph  [assumptions=21, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  by consistency_graph  [assumptions=10, ontology=1]
