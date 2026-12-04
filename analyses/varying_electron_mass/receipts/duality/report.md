# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-db87a4ac2bb8d1c8bb97efeddc185fc9b895cedacc2b7198c3fd61be2e1f7595`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `3c72fb1f9d64aee2e1da208da8c33290159e8ad6802bcba0a39d82345367cee5`
- Inputs SHA-256: `65202123fec930382c2b48cae0aae2d86fd45fdb9ca0bbac2e107f78c3df222c`
- Body SHA-256: `183196ede5ad7f375ad16575e674b25e42be5ff7203551c5bd3e646451dfbce9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=2, candidate_assumptions=13, price=15
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
