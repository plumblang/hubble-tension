# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-bde5f24da58bf8e741b6af988347813a75b2b8c12eb6d0cf868b6452b40d9892`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `0c230ab1ae24da3a67b8d400f897bb012232190c71474d3749498acb9603a567`
- Inputs SHA-256: `7ab352faa51c0519d5c73b5c591d6cae7cf064faf6a30873b3e6928637750757`
- Body SHA-256: `cb3c07e9ef0436b5bb631f8fe5fa916f786d69cd21d3d92cddd4127d09b56cd6`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=6, candidate_assumptions=5, price=14
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02235638308`, `cdm = 0.1146573917`, `little_h = 0.6686827166`, `neff = 2.833508707`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7159624348091665/281474976710656, 7159624348093517/281474976710656] (~[25.436095, 25.436095]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=15, ontology=1]
