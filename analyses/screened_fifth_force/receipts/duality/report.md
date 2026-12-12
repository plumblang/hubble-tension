# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-92ffe338faec583185230d0382d12549e89fe55fc954f7b6d61030ea8f993eac`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `3888ff5cfc2cc4785fd11f8e66ff0e8259e964dd74a92b908d0cf2183f1fc003`
- Inputs SHA-256: `c2cf2dd09950100200474a73c657272b8e8729acfbf16575fb4150b55c1806de`
- Body SHA-256: `c2ba7ecaa3af23ccd046a56aaad4fbde26b127a45124babd24bedf24207bd38f`

## Experiment `duality`

Theory `screened_fifth_force`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `x`.

## Audit Summary

- Status: `unaffected`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `no_active_readers`
- domain `screened_fifth_force  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, x`
- unused `x`
- premises `open=2`
- baseline `flat_lcdm_duality  no_active_readers`
- readers `x  []`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=7  met
  - std.cosmology.duality  free_parameters <= 4  actual=1  met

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
| `postulates` | 2 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  by consistency_graph  [assumptions=6, ontology=2]
