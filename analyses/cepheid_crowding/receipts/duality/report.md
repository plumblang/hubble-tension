# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-13c9ad904def359f2f3fcb728883343d11d2bdb59fac552a7dc4b8f9af5b6391`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `14039723da5a6afc5bb61190ce9bdcc57fc8e3a0e6914000118a9abae7433c49`
- Inputs SHA-256: `3060098b8a8f5a06c303350ac9c8fd9c0fb5e188938cd2cd4f970cc95686cb09`
- Body SHA-256: `02e4f2af92ceca061bc0e546d887c4ec223501c11ab49e4ef54531c633ba3674`

## Experiment `duality`

Theory `cepheid_crowding`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `fraction`, `little_h`, `sigma8`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `cepheid_crowding  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, sigma8, fraction`
- unused `fraction, sigma8`
- premises `open=2`
- baseline `flat_lcdm_duality  no_active_readers`
- readers `fraction  []`
- readers `sigma8  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=5  met
  - std.cosmology.duality  free_parameters <= 4  actual=2  met

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.flat_lcdm_background` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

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
