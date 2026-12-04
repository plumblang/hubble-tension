# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-3cf014746340aac937b1c426218b6cb87a947137a0b8812fdd30c26e00d1c62f`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `a55b26579ae9c6446ad5474e34ca599f09dfeded4151f05f697ef0dd49b9fa20`
- Inputs SHA-256: `81991fe72e4a7f969b49b59770c8a30922aa83988c9e1ed90564e976971879d4`
- Body SHA-256: `1d47199e34d3cb516c84dc25b4894bff8b2c9e3a1cd27728a3b866946dfc6563`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=4, price=3
- Fixed Parameters: `little_h = 0.73264`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=7, ontology=1]
