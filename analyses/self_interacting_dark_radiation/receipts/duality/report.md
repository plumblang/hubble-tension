# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-cefb2f25f4972291f1b6672c5c27c0a0992fca4f884ae1e5741befdd54099ac6`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `e8f90c490980c70b9a5c5dbdda81ae0c90069d09a4c6e35fa42da1d04c12a173`
- Inputs SHA-256: `dc3366e998e4b011ad23b19594f3270bd413dd717f873ee1b35d797c1d4995bd`
- Body SHA-256: `831c06a25f2a144933adee62189f4045ef319ab43c95843ee95c7d30538a236d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=2, candidate_assumptions=14, price=13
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
