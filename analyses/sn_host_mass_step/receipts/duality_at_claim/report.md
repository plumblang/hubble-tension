# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-fb4db560ae8f8d5c12fd1d5ec9e3598ee47d83ce36c3c8000ac5e63b007bb233`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `ac76e811c4173e3e5f3aaa82b7a8b2ccb2ba95258b72bce5801ee4807d19ccf9`
- Inputs SHA-256: `1fc841b2087803a815f1eb00740ad3d756c4e73516af4a20896405abb5464608`
- Body SHA-256: `9abc2e2cc559c3726671332b93a946ee83577a65b8ae8e26a527371849a75ebd`

## Experiment `duality_at_claim`

Theory `sn_host_mass_step`.
Published fit `sn_host_mass_step`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`.

## Audit Summary

- Status: `consistent`
- Next Action: `review_assumptions`
- empirical `agreement`
- scope `complete`
- surplus `no_added_parameters`
- domain `sn_host_mass_step  fixed_slice`
- fixed `little_h = 0.73264`
- unprobed `b, bc, M_B, delay`
- witness `verified assignment in std.cosmology.duality::duality_tilt`
- verified `little_h = 4579/6250`
- premises `open=2`
- baseline `flat_lcdm_duality  no_added_parameters`
- Results are conditional on the recorded premises and apply to this fixed slice only.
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
| `tested_domain` | 1 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  by consistency_graph  [assumptions=7, ontology=1]
