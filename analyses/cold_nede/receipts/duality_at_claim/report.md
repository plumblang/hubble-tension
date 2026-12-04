# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-01248998841dd610eb0b047788db47a69650d8ea99eb93f18079133509270772`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `5851089463d26d1c56ca7f8126fe7d5f3dc7fbfb90f41c656b9c1a3ad1541dcf`
- Inputs SHA-256: `28afb14761df3a3cd8baedbf3c8523a1404b6d1dde7440db1c739df40dc8b44f`
- Body SHA-256: `32b95b010f9a43ba3b7d18cf082bda30a14aa8a0af5bc0d305e93025c2d15315`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=0, candidate_assumptions=1, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=11, ontology=2]
