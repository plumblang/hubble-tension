# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-1dddecc364226d5053e58041ec575a892582ead00c729db9b1c6ebb9ecf3f24c`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `b170c711b22b157bef252d47e48e19784eb3ba9338d4c2bf078babbc4ff56cbf`
- Inputs SHA-256: `70fc2689a7fc1d253eb0e672b326fbf04d11857333cbf177fd9aef954ed58d26`
- Body SHA-256: `ecfcdd833ed8e92fafa40eadda8b25d8a3eaca808f8e91ae873b0df6d36b34d2`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=14, dropped_assumptions=9, candidate_assumptions=5, price=26
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.r22_kinematic_q0j0
- Fixed Parameters: `F = 0.675`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=5, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
