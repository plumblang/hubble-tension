# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-eb62944e43ab379f86c5e7d496ff9f8dd500e9d9cd00f4fbc39c9d28d0287874`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `63d08c38512e9c6f29148e7a7b32c39d4d7f9ff30aa7edc7d9ca14a8ee6b4a8a`
- Inputs SHA-256: `a96fd1a5c8fb134f1fde79d7fc6d72df5bde5b4801532581d92306e1859215d6`
- Body SHA-256: `1bf48feea106ed2c998fc4db87f6bc16806266ac485cc7db2c695eabd6e35620`

## Experiment `growth_at_claim`

Theory `cepheid_crowding`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `sigma8`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `cepheid_crowding  fixed_slice`
- fixed `fraction = 1`
- profiled `bc in [0.13, 0.15]`
- profiled `little_h in [0.6, 0.8]`
- profiled `sigma8 in [0.7, 0.88]`
- unprobed `b, M_B, delay`
- witness `verified assignment in std.cosmology.growth::global_joint`
- verified `bc = 7/50`
- verified `fraction = 1`
- verified `little_h = 7/10`
- verified `sigma8 = 79/100`
- unused `fraction`
- premises `open=3`
- baseline `flat_lcdm_growth  no_active_readers`
- readers `fraction  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=4
- Study admission `within_limits`
  - std.cosmology.growth  price <= 12  actual=4  met
  - std.cosmology.growth  free_parameters <= 4  actual=1  met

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
| `tested_domain` | 12 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=403787561138589470794118327780757786605/170141183460469231731687303715884105728 dimensionless (~2.37325))  by consistency_graph  [assumptions=16, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=2047383357520010876098925015692123536703125/3823412674723664575474477089103347623919616 dimensionless (~0.535486))  by consistency_graph  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  by consistency_graph  [assumptions=6, ontology=0]
