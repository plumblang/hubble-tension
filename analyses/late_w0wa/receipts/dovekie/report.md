# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-41194335d1be3b7ea5e8c1d55a5275cee377dfad3b02e1e3d7f511768ecfda7b`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `6332d17affc53067c018a71e8fdc01ba1cbc6a628e36174eb41b242e21d14726`
- Inputs SHA-256: `c201c984d928b34f48fb03c6f4ddafbf1908aa751c9e530ee62e6e1d384999f4`
- Body SHA-256: `83f6622bb7b55e77abf0b35b91c012eba6b7b60b6403f1e22b28dacba33f5eb3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=8, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=8, price=24
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNASSESSED(NoApplicableChecker)  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=2]
