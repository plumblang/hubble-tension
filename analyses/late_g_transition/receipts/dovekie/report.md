# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-99cabd26e67fe7213e312d45578d036dd8652292afbc92c9ae2ea44469a73ed0`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `5255626b94eb65b35699b2264b1456114d0e8f1821aa8ba904e0dda19fa23db2`
- Inputs SHA-256: `1bbb8d2776f3603da10d21a3fc03f428baa3d8f4fca1fda0e92fc0bcdf37d501`
- Body SHA-256: `3b8e09c671ac161c1711178d26e8a6398e933166af96996313fb065dc421d0fc`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=5, numeric_literals=2, dropped_assumptions=10, candidate_assumptions=4, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[1657202743730465/70368744177664, 6628810974923641/281474976710656] (~[23.550267, 23.550267]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=10, ontology=1]
