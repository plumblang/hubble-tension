# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-158ae76f63aa28aa74f0a050c0c83ace5e346e2b1bd10064e798bdb0d66a4acd`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `fa34099ec167915673f0de91962caa2c86a3cc9cb5ed2467a4029ef6db4621d9`
- Inputs SHA-256: `55879e66fd7d5ee8be796a53aa0a013167207c3b260430ed79e4d4b2ec4eafcd`
- Body SHA-256: `e8dc2b9b8cb7b81f213406a0df14407a195d57d0ffdd9f99e9cea96905721424`

## Experiment `duality_at_claim`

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
- unprobed `little_h, b, bc, M_B, delay, sigma8`
- witness `verified assignment in std.cosmology.duality::duality_tilt`
- verified `fraction = 1`
- unused `fraction, sigma8`
- premises `open=2`
- baseline `flat_lcdm_duality  no_active_readers`
- readers `fraction  []`
- readers `sigma8  []`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=5  met
  - std.cosmology.duality  free_parameters <= 4  actual=2  met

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
| `tested_domain` | 1 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  by consistency_graph  [assumptions=6, ontology=1]
