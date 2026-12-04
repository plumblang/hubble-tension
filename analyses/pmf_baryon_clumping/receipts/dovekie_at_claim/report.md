# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-d4fb09334d3ace1acd2310033f0fd7365c2c0e6799596260a3c2e9f074810f3d`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `32631c0ccc22feda5e548b81f92c01e4c544f25ac0cbcc4a07500679862f184f`
- Inputs SHA-256: `70a20a92a6bfca786a7e88071e3d3387146ec6283dc79cf5e3a2661fab1b35f5`
- Body SHA-256: `fbbaf0ff78ae9489ae0ad99e9153736c1744c3006b091d178bcd639e67fd1c73`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=32, dropped_assumptions=6, candidate_assumptions=10, price=40
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02279`, `bc = 0.14199`, `little_h = 0.6993`, `pmf = 9.6e-16 T`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=15, ontology=1]
