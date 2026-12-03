# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-72f39ee381d71139492ca2402e9c66d0433d9b0e1f8e9bb49cd3762f03d4a9fc`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `64fdcb7bce479db84e1f6027371745a43dd0be8d9e05dbf6e655eecb494efee8`
- Inputs SHA-256: `7464fe55e3096cb0ed5192bb484b302dad244af4e9ffa03a919160fd44cc2b3a`
- Body SHA-256: `701e13aa18a0f7e8f468d33182a3d879c8eed9cccbbff92ffd7091a85602f166`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=0, candidate_assumptions=1, price=16
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
