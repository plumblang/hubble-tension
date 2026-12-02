# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-42b612fa251f108ae6a6924d5bf88189826d7a1f4098b7cc58feeaa04e66b3a9`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `bce497213058d4883d15ca6b25d3765c2ff2f0461c84cba267d11a68c87d4dad`
- Inputs SHA-256: `c59dcecb98182a484372bb863e241f2f40c9b494c181910245e1e0957ce2ed65`
- Body SHA-256: `eada6871225062dd0d5fc42f6e0bd900c17780e16e14b7fe0c823b44f0a9c7c0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=99, dropped_assumptions=7, candidate_assumptions=8, price=109
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 1 |
| `compared` | 1 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNASSESSED(NoApplicableChecker)  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=2]
