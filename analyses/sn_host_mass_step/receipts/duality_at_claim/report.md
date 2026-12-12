# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-aa59816efd552a58e3874e2c5e94c98b4b9248523781feb805a4e35ced79f46e`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `a196c0706d0b468ede8fd66699fd40d9f9e6d8243e9a54fd97f39f6621b82e69`
- Inputs SHA-256: `d121cc9e5058b7c76571356562bf0b902bb8749e223357d99008b393ecab943f`
- Body SHA-256: `eb1c4a23207e1e8f551f25b0d01b37563f863907a37d6b39e37fe4d548cdcf0a`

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
| `tested_domain` | 1 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  by consistency_graph  [assumptions=7, ontology=1]
