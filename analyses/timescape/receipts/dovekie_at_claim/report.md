# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-eae08d8790abffe620790a0b085d9dbf824a88e47ef90795208d5e5cd4a5ca88`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `f9a615f36aee87b23e5fa62cdda455bec9df660157aae125d20b786e2ce14959`
- Inputs SHA-256: `807e925ca809f3cd868302b5e1f3c4a3c2665ed2a9642766295daecb44418c4a`
- Body SHA-256: `e49b22873806a314a4a8306fbfe286641a52e27afc88148ebbd330eb7d407ce0`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=9, candidate_assumptions=5, price=26
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=5, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
