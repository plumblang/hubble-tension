# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-9de90ff4c5a9a3c17f4d647b96eea89da65b36e3a6064ccf938a49d81c40f4d9`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `00fe155d6a029fd7a7dddce98acb4e882f6234f9722f6f3063acbd208cb7ff1a`
- Inputs SHA-256: `d19820453b82611479335bb9b72c5f7fabd1ac6ab4c09530fdaeb68c2144027d`
- Body SHA-256: `4995e922ecc3dbae3b57ccf0e925461ba30d085b7b95ee76a7617e74fdab6d97`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02269756303`, `cdm = 0.1199036898`, `little_h = 0.6949951035`, `mass_ratio = 1.007901667`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
