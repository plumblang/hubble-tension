# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-cf1c83b5fc316dde1a9687ad843ba6756d9d65854a0631f86c95d02855492466`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `566811a38c77c65300a72355675ccf4b7fae5dfc4c07d47d2be466a3f47cadf6`
- Inputs SHA-256: `e6bb0981cd05c625be27d238013b81d2f5aaf4e2fd22022a0b6c87f3019edf24`
- Body SHA-256: `a05ca6e33fca82f0f144e1013251925e3a0e0648236395609e52cef57aaa46b8`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=1, candidate_assumptions=13, price=19
- Limits Exceeded: limit price <= 12
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=96114166529986381212396901303137215245966777189729/17616243149583471749733117581098079301701118928900 dimensionless (~5.455997))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=245434163786949640075288986483194553647/42535295865117307932921825928971026432 dimensionless (~5.770129))  [assumptions=21, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=10, ontology=1]
