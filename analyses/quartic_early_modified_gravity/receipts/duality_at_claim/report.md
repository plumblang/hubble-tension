# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-8c5940e2db75cca12ef88eb1cf055c32b371a15dddcd7c2b05e12187f09811fa`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `566049726e4050ca867f437746aebbd19ccdbfb60bd117ef7a5ece368524bb72`
- Inputs SHA-256: `60122749a5443b1b50d0ee5fd8843a0fd0a9d2df71fbd8420d4360e0fda398da`
- Body SHA-256: `603f9b467d36c8704e2f96b77bf85be0ac7291cf7be0c43720fb14ef0d700fc3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=0, candidate_assumptions=1, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
