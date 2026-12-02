# Plumb Receipt: `research/bbn_rates/early_dark_energy.plumb`

- Attempt: `attempt-ebea3e0e168dc5c35ff25c2f7f4e1318ebe3d4701422ad9db69014e6c46a52e3`
- Target: `research/bbn_rates/early_dark_energy.plumb`
- IR SHA-256: `26558c1f37fbd59a4a61748b54b96bebf1b3ae7866d2b08677aff307b5d65e14`
- Inputs SHA-256: `25f68b1347802e51c4a55059180a84daa937973d7599f98a2db51da774872657`
- Body SHA-256: `870ea46afbd72e19b7aee24178acb77ccaa7976fb6f9521df6054d925ba5b118`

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
