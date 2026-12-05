# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-aa0a32196f20a1b9f623f46524f695c3e592ab1e5c5bc617d414c9c9e310ffd2`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `27f76ccc5d2c1d01a37806c4eefccdc09045c954b5e8f1e12937466568f9a455`
- Inputs SHA-256: `c7663ff8fc23ec7a8d7f936b9727b8759f26e50d906ad31eee413d7106e86503`
- Body SHA-256: `b8a242cc9d7382ae966de49e3d6f00a72df2141a8e7644d83ae4508b740a84ad`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=4, numeric_literals=23, dropped_assumptions=6, candidate_assumptions=16, price=33
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.022718`, `bc = 0.151518`, `little_h = 0.714`, `log_zt = 4.27`, `n_ir = 0.59`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=17, ontology=2]
