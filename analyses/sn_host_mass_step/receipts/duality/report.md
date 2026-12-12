# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-053a42c43f67e0d9c9163dabfdc80dac938c9ff746eb2e3ba0775e9182b90295`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `aaf42ecbd7e394703a841a552867f4199b3923eeed3de0a91830db36532faf18`
- Inputs SHA-256: `c259ee0ed31a7da956192eb7658559d2f87ce9c6eaab975cdff38cbe2d8196d8`
- Body SHA-256: `50b2ff89a6e5c4162d45b04af90d61ae92d8638ea234052aed334b352aa1a000`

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
| `empirical_floor` | 3 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  by consistency_graph  [assumptions=6, ontology=1]
