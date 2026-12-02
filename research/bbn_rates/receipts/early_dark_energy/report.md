# Plumb Receipt: `research/bbn_rates/early_dark_energy.plumb`

- Attempt: `attempt-d43bfa2b8878da20a2013cf0eda15e12df1bf642a2fa618692178779f574547c`
- Target: `research/bbn_rates/early_dark_energy.plumb`
- IR SHA-256: `00701dd43167d95f6f637e32c231989f377df144e0571319c8bd4bbb484d6148`
- Inputs SHA-256: `a8cac34c3d9d00a593302fb296cfa4cfdfd5a9d35ff906157c95c78a54510da9`
- Body SHA-256: `a826a8cde351aaff118ac2634c5456efc0429123de2c5e70a2b5882089759bd6`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 1 |
| `compared` | 2 |
| `conflict` | 2 |

## Findings

  - parthenope_jhaveri               COMPARED(chi2=529/900 dimensionless)  [assumptions=7, ontology=1]
  - parthenope_poulin                COMPARED(chi2=169/81 dimensionless)  [assumptions=7, ontology=1]
  - primat_jhaveri                   CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_jhaveri]; joint chi2 >= 1498246258423690000/163273459938922681  [assumptions=7, ontology=1]
  - primat_poulin                    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_poulin]; joint chi2 >= 4327876739560000/258884077123201  [assumptions=7, ontology=1]
  - release_tests_share_cooke        BLOCKED(UnknownDatasetDependence): `mossa_2020_bbn_baryon_density` and `cooke_minus_poulin` both read the literal value of `cooke_2018_dh`, so the joint comparison would count it twice  [assumptions=10, ontology=1]
