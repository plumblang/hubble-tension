# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-7ff4c81c1854e6c55b1af66f2fcd0a8369d7eea25010d0123cdc0fd131a8f918`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `3366bb5fb088cd9f6d283334f912e068533b865f49fa6f03f4654df6c172fcd1`
- Inputs SHA-256: `669ad156a589ca90c9d4e0806bcb029308cee9ed9f4aecc58464b9537bc8d542`
- Body SHA-256: `7677bf0b0b6c19d0808a670f5c7e1b63627c6214d07059b706558e26443aad11`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=16, dropped_assumptions=6, candidate_assumptions=5, price=23
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 67 boxes (search limit 64)  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
