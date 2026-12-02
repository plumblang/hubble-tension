# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-4b57e634ee7e1cfe5eb6bf8b42da4d9d9eb89026ecf4f0fd10dc9749da23929c`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `0aa7ff37d3a770c86fa47388f89cf668ec3606ef67793ca24ea5116e65d4a710`
- Inputs SHA-256: `96136f3efada7e9d88f147a7c0d0675bd1de8d6dafc075de917c6672a41943f2`
- Body SHA-256: `18d1cf8498d2aed69681df71a9104cbc3f828f5db1fc978b17bcc640f2254516`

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

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn UNASSESSED(NoApplicableChecker)  [assumptions=13, ontology=2]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=2]
