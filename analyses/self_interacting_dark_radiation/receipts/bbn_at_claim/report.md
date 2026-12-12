# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-8d048c3e5cce0c63767fb8ac4237ecc8207922eefa20188b8d408ea505d95f15`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `52be1d71f98f625370fbc0029c62e5bb7d5fe639a170944bb03312b502a247d8`
- Inputs SHA-256: `2126c3aadb93507768118d9b5cc5e7ffc0043ced42ce2e419b4b9b89ac52c67d`
- Body SHA-256: `65f68c0b0c1e62693a6f475fddcae723d4bbaaab5ebcfb270a748d304a449392`

## Experiment `bbn_at_claim`

Theory `self_interacting_dark_radiation`.
Published fit `act_sidr`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_baseline_conflict`
- domain `self_interacting_dark_radiation  fixed_slice`
- fixed `b = 0.02259426168`
- fixed `cdm = 0.1181630366`
- fixed `fluid_neff = 0.02281103436`
- fixed `little_h = 0.684357927`
- unprobed `M_B, delay`
- witness `verified assignment in std.cosmology.bbn::global_joint`
- verified `b = 282428271/12500000000`
- verified `cdm = 590815183/5000000000`
- verified `fluid_neff = 570275859/25000000000`
- verified `little_h = 684357927/1000000000`
- unused `cdm`
- premises `open=1`
- baseline `flat_lcdm_background  no_baseline_conflict`
- readers `cdm  []`
- readers `fluid_neff  [aver_2021_yp, cooke_2018_dh]`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=3, numeric_literals=7, dropped_assumptions=2, candidate_assumptions=14, price=12
- Study admission `within_limits`
  - std.cosmology.bbn  price <= 12  actual=12  met
  - std.cosmology.bbn  free_parameters <= 4  actual=3  met

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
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
| `open_premises` | 1 |
| `tested_domain` | 12 |

Open premises: `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=507256479449805034921671358262505645643/87112285931760246646623899502532662132736 dimensionless (~0.005823))  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=501637318206567364695194554042848209169/1361129467683753853853498429727072845824 dimensionless (~0.368545))  by consistency_graph  [assumptions=17, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=146106987439802821156959287184618501523046875/402807210148459380493988911299711029701771264 dimensionless (~0.362722))  by consistency_graph  [assumptions=8, ontology=1]
