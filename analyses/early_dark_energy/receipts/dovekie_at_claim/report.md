# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-bc581984c96503f65a818118d9b7d61d0cda5b6b39908c333e99b6deb0213090`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `3214a88ca89cbc9e0efd1c374b8198fe7be1ecf4d6591ddcca0484463a99ab07`
- Inputs SHA-256: `793c7373d472ef00a7761c0b05466065365d16a15ea0476a4f3d1d292d2f6678`
- Body SHA-256: `a279377ca3bda497b24d0ebf1b5606c73824717c31551c53d94d93b32e8e9b6f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=16, dropped_assumptions=6, candidate_assumptions=5, price=23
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
