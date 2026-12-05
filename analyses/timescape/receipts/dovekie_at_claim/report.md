# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-f99d367c926a521d7c487342e913bf429b713d93d63b2c4fcfde07a948996f56`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `5da32026eebbd87aaa0b59fd4e2c425a9487a254ece129bb389fe9fcea1cd4df`
- Inputs SHA-256: `078c6e1eb8e387371683ecfd41316c9f91fc127563bfc63c5bd6b1e661180beb`
- Body SHA-256: `912e736286f93e3fd07003a41683b0239b53061a5c47fe7735448bbc8f8332da`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=14, dropped_assumptions=10, candidate_assumptions=5, price=27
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
