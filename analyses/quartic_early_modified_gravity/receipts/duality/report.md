# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-a9de073b26d6e317721f71ad4ea981b98120e4fe85b943148eb2b97153a55406`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `0e92b171633e42c2f7fbf2acefd6cde0aaf8a8dcb636730011c457f4d877c1d3`
- Inputs SHA-256: `02a9fbaa26d26c47ba4e324fc1dea3701caa80cb3b6fef18c22c853da2819e7b`
- Body SHA-256: `48fd26fe83ec0d80ac890b8303353c5c5437cdfb4d062e779a7485e34a7358ae`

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
