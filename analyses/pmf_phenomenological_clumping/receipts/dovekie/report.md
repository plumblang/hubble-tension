# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-c18b34ad40bec3cae86794f32b5fc04c45d0fc717b84b0f0628b43775d22ed1e`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `86e3e275a053f4a0f36d5eac8be6f6dae0812dda62ca87a6a40df3e31272f867`
- Inputs SHA-256: `6f04ef4601ce03a7cc788f9cb2a130ccdeeabadddc3aa66208c90e26aac6e84b`
- Body SHA-256: `5145ce394f0601b929f31785ce4f100b285662654b15af3269d4e5fff166e78b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=11, dropped_assumptions=10, candidate_assumptions=12, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: clumping, delay
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[1655006685627591/70368744177664, 3310013371256083/140737488355328] (~[23.51906, 23.51906]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
