# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-058c33c5e629d45862572b4094d8d0060c47a3d5a6453469e26e1094c451dae9`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `4d673c3df8d82a284a1228c609bc95dcd46959a328fc0866fc130ec2d4b807d2`
- Inputs SHA-256: `bc0b268fb4911cbb81d2594a8bf606df2560ac3bd08a7e59a5c76e51a39abde4`
- Body SHA-256: `0ae35e5e46d9deeb4421f3ff8389730f74320254208ca241bdbea690ece06d5a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=1, price=7
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
