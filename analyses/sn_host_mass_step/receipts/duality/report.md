# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-5e6a9397dbb0adc71eb20f4c5c321458c9879e25e33c761dcbe3b8989ae5229b`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `c83c1b5ae08e64d501264774a2b1fdc37450f57e58f3e6a5b136d85ef382b4b0`
- Inputs SHA-256: `8ec154c21ef42d9aaa1e6f42bad47025b354205d9ce3786f081e7611cb52b305`
- Body SHA-256: `c39c0a55207d461ccc167418fff9fe9e7b586312e7eee5af4e0170c7352aecec`

## Experiment `duality`

Theory `sn_host_mass_step`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`.

## Audit Summary

- Status: `consistent`
- Next Action: `review_assumptions`
- empirical `agreement`
- scope `complete`
- surplus `no_added_parameters`
- domain `sn_host_mass_step  declared_domain`
- unprobed `little_h, b, bc, M_B, delay`
- premises `open=2`
- baseline `flat_lcdm_duality  no_added_parameters`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=0, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=9, price=2
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=2  met
  - std.cosmology.duality  free_parameters <= 4  actual=0  met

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
| `empirical_floor` | 3 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  by consistency_graph  [assumptions=6, ontology=1]
