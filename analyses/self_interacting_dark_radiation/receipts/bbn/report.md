# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-5be0ab2f33ff7f6806eb1480f81a1d7a5569e7771d5bd5b059d8fcc97f9975d5`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `5fdb939eec6395fde73e70d896428c2b824e5b34610de156c4b34dcc1496c883`
- Inputs SHA-256: `6542701fdd5446d8ae02536ddaef0ca1ff3d9ce610a5cfd9063600bd74be34fb`
- Body SHA-256: `d36eebf2a6a8b728f5828053b823322679249e55a0d568312ff5c5c92fb8a9d3`

## Experiment `bbn`

Theory `self_interacting_dark_radiation`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `fluid_neff`, `little_h`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_baseline_conflict`
- domain `self_interacting_dark_radiation  declared_domain`
- profiled `b in [0.017, 0.027]`
- profiled `fluid_neff in [0, 6]`
- unprobed `little_h, M_B, delay, cdm`
- witness `verified assignment in std.cosmology.bbn::global_joint`
- verified `b = 367/16000`
- verified `fluid_neff = 3/8`
- unused `cdm`
- premises `open=1`
- baseline `flat_lcdm_background  no_baseline_conflict`
- readers `cdm  []`
- readers `fluid_neff  [aver_2021_yp, cooke_2018_dh]`
- Results are conditional on the recorded premises and apply to the declared domain.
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
| `tested_domain` | 6 |

Open premises: `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=354573264834800954515250554988554224117/5444517870735015415413993718908291383296 dimensionless (~0.065125))  by consistency_graph  [assumptions=6, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=564294142887350171883695481569944252191/85070591730234615865843651857942052864 dimensionless (~6.633246))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  by consistency_graph  [assumptions=6, ontology=1]
