# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-b81c1da1e07abcad87881a0226d65875506f3c93ddc0ca559e862118da9c848c`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `d1d1e9b87909cae075baf31c8b22504eef7056cd3c842c06812ce8486255c4b3`
- Inputs SHA-256: `37e7a4d4cbabb9465258a51927e07bd8bd41307eac167f2b67b4d229cd9022a5`
- Body SHA-256: `9959c05a0dd27586d985a59fe392ffa86b9ea631c5a13b5740dc48a01fb86ace`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=2, candidate_assumptions=12, price=19
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
