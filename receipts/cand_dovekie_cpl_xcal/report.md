# Plumb Receipt: `ladder/candidates/cand_dovekie_cpl_xcal.plumb`

- Attempt: `attempt-4d93e5b6d4be61f7b591f3420546d259cf43bcbbfa1d6578a2423620c7420e93`
- Target: `ladder/candidates/cand_dovekie_cpl_xcal.plumb`
- IR SHA-256: `779355302931864bd4fa1e43f16a6f82f5e0000e2306494a42bf9f12f3dd05d6`
- Inputs SHA-256: `d840f8cf8fe272b259d1734a109f7097950763ddfea3c78da967abe7829628f5`
- Body SHA-256: `524d06ca982f772dc2a370d8bbe834bdf096f0b4450dd2a2c2b3d9a05f86fe75`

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
  - hubble.dovekie_claim4::dovekie_sn COMPARED(chi2=[5220384125186521/281474976710656, 5220384125187983/281474976710656] (~[18.54653, 18.54653]))  [assumptions=10, ontology=1]
  - hubble.dovekie_claim4::global_joint COMPARED(chi2=[129846149235852154851/4611686018427387904, 519384596943569308031/18446744073709551616] (~[28.155895, 28.155895]))  [assumptions=23, ontology=1]
