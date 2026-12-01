# Plumb Receipt: `ladder/candidates/cand_dovekie_cpl_xcal.plumb`

- Attempt: `attempt-77068d4a57a1d4eeef0a493e83013c10b29270ebee1ec958d70fd92ad352308e`
- Target: `ladder/candidates/cand_dovekie_cpl_xcal.plumb`
- IR SHA-256: `481074102a459f47dab48f990ffeb3f13407e2cff439dc73862b9ba3cde0424b`
- Inputs SHA-256: `6fa2f6ce56039e3c6a47876381ee4e8299f89514f204eec513691ec6f7bb52fc`
- Body SHA-256: `fbcdf8a2c6faa6a6cf759d042b7be46b89eef1e4495ad34e815486fe7e2b346a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=7, dropped_assumptions=0, candidate_assumptions=0, price=7
- Unused Parameters: M_B

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 3 |
| `unassessed` | 1 |

## Findings

  - cpl_cmb_damping                  UNASSESSED(NoCatalogueEntry): Full CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - hubble.dovekie_claim4::bao       COMPARED(chi2.hi=96127120476847159943732496008460200215504560771289117709/10003482768660258795076436401372266224790589412818812928 dimensionless (~9.609365))  [assumptions=8, ontology=1]
  - hubble.dovekie_claim4::dovekie_sn COMPARED(chi2=[342123094028224067647/18446744073709551616, 171061547014159747315/9223372036854775808] (~[18.54653, 18.54653]))  [assumptions=10, ontology=1]
  - hubble.dovekie_claim4::global_joint COMPARED(chi2=[129846149235852211699/4611686018427387904, 129846149235892287193/4611686018427387904] (~[28.155895, 28.155895]))  [assumptions=23, ontology=1]
