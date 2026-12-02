# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-ddbf99af56210bfeaa43ce5ff9a5c26bf4ba845d716e75ececd2866a9f130bea`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `8e555b26b86c5ca7dc9d367cb6c50c4fcb9c98d6dd68f7bb2698d397d8a11cd3`
- Inputs SHA-256: `13f4c5d81cdee609158b9b87c375b3d88387eac105ab04d128bd9621a4ed8432`
- Body SHA-256: `8c883acc90cf13c6c91fa754e4be8174224fc53ef4cba2f2301aaa075b4e270a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=1, price=7
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_2026_duality_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
