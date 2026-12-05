# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-fdcbf2e3de9a8b4ba9858eb1d22d424e573343de90d9412bd0f2e77a07893dc7`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `566811a38c77c65300a72355675ccf4b7fae5dfc4c07d47d2be466a3f47cadf6`
- Inputs SHA-256: `e6bb0981cd05c625be27d238013b81d2f5aaf4e2fd22022a0b6c87f3019edf24`
- Body SHA-256: `8f2ee248b03ecf0e5d609bbc09240d52b7d21e5e8d66a66ac375cc3cd3a53dd4`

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

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=464144877595969240508332691035020439811/85070591730234615865843651857942052864 dimensionless (~5.455997))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=490868327573899280150577972966389107295/85070591730234615865843651857942052864 dimensionless (~5.770129))  [assumptions=21, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=10, ontology=1]
