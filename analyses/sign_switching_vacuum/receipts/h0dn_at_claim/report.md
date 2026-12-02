# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-509040d2686e870d0b2cac3295e3924150bd0069af5a020a6903daa03ac79e94`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `6d03dcdabf8fdb7164fbe4599658a9f5dafe08e51eec449d31744e4ae25a8175`
- Inputs SHA-256: `5fe71c1d4bb7315c87832980b0bca396b03a8e1af62c6ab36bd571e51c3b8ad0`
- Body SHA-256: `b6a83cc8ae87b621eb6ce105302b83d74009529fe76f261bdf37b37d53c19556`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=99, dropped_assumptions=2, candidate_assumptions=16, price=103
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2.hi=5762520008528586042736038533767762079503/2722258935367507707706996859454145691648 dimensionless (~2.116816))  [assumptions=17, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=15, ontology=2]
