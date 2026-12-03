# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-952b382eb187b1838c88f1dd7978f9c007e2ac12dd3a7b5c19a2e179b4120289`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `6ed3cbebd4651c86296e3b9aaf86a749460fbe82911b1dfdbfeb9a41372deedf`
- Inputs SHA-256: `d11f7b544096a6b9cccf9b88823e7f60642b3070b99ee34e45e48fd3c304d7c6`
- Body SHA-256: `8c675e894f0ea0a794aec8a4cdb4125bbc8c991e4d0c7a08532f589f414a8ba8`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=0, candidate_assumptions=1, price=20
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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
