# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-11530b44b158289e3d3330023d3dd752f0d56e296fdb5831160d0d8f126cfbc2`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `25934fca3d3c9f0d69a78d782af64b3e545deff57792c00519f9b78d11575675`
- Inputs SHA-256: `5182c9756be7474c9700b3577b452e5926416039ac4edb19a0e166cd87e93a9f`
- Body SHA-256: `1acadd803c6b7f9bc90fce06ca06d0823ddc778a82fceb8f07f93bd2087f3017`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=8, numeric_literals=10, dropped_assumptions=7, candidate_assumptions=9, price=25
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNASSESSED(NoApplicableChecker)  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=14, ontology=2]
