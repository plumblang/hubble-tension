# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-4f4a6f168fc1f3313c1c1ceec67b83f21560114280db4e04ef24b25804661a04`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `8ee1b57a3ee73823395ecb87e798443f4685c4f31a47c4e570c1a78a77058e52`
- Inputs SHA-256: `6a0ebc719c31260e28684ecffb461aefaf500f43928e2868e78ee999de27b33b`
- Body SHA-256: `13073e98c167d83a1514ebe03951024caf275b29490c520fdad32e4558274b41`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=7, dropped_assumptions=6, candidate_assumptions=6, price=16
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6541514019168811/281474976710656, 1635378504792655/70368744177664] (~[23.240126, 23.240126]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
