# Plumb Receipt: `research/bbn_rates/varying_electron_mass.plumb`

- Attempt: `attempt-0884c70b58459d9f22e2723e969fdb2f4344a1d25006ded036b4791e5415569e`
- Target: `research/bbn_rates/varying_electron_mass.plumb`
- IR SHA-256: `0bb054eeeec82f3da90f26c1294484fb8841a23cffcc82add67c3de9f42813c8`
- Inputs SHA-256: `02a119a5cca2b66916c76f2532bc34d7b71a5e227c1b57d02d8255ec8f69ac62`
- Body SHA-256: `0fd45c58f53b08f38f3df503716c1405024626083cb81a3dd1129b538e5fe266`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `compared` | 1 |
| `conflict` | 1 |

## Findings

  - parthenope_post_bbn_mass         COMPARED(chi2=150113978914201/144000000000000 dimensionless (~1.042458))  [assumptions=6, ontology=1]
  - primat_post_bbn_mass             CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_post_bbn_mass]; joint chi2 >= 76459495388914560691285690000/6508775832706258113100360681  [assumptions=7, ontology=1]
