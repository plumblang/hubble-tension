# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-5f8e87e0bb6d61e882db69a0c6a943f2ed04c58da2001b430f60ae7f36884e30`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `cb06199578a1c03c2804bc1efb6fe9e3f04d67422562266fcbc056e9ae2fd2fc`
- Inputs SHA-256: `da800d7f59758c926878baf546e482ba882a1ce8ed7f460a9412d66c8525dbe6`
- Body SHA-256: `6e6d4832ab97ea31ac6b56bceda125e23a9407153fbd8b04a947b003fcb20da0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=13
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.022606`, `bc = 0.149966`, `f_c = 0.09`, `little_h = 0.7087`, `log_zc = 3.54`, `theta_i = 2.76`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=12, ontology=2]
