# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-924c3e799d2bdac3acee5f40c98643e0359a0fa8a028679b774bb48d0e58de5e`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `0cd94fc5e1d96483cb20ccc54be6f80becf39bac7590796a1dfc171e1ca854a9`
- Inputs SHA-256: `1dd2d696acad8124285d26ac1d2a986c18808b26a3cd5c9bf07636b8ae7c4226`
- Body SHA-256: `4efdd0a22910614375d054170584e105857a25df606f3bdba8af1ceec7cb1244`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=3, candidate_assumptions=2, price=23
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
