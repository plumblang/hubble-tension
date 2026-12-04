# Plumb Receipt: `research/bbn_rates/early_dark_energy.plumb`

- Attempt: `attempt-93cfdaccd17dd35ecb3d89b85e59f468f6e837d5cbe8247f24b5a7eee425b111`
- Target: `research/bbn_rates/early_dark_energy.plumb`
- IR SHA-256: `1db93bfeb61b4d02b5e0b2b3d23daa211018b3844f03ecc31a49ea3cf8885dd3`
- Inputs SHA-256: `23b58a8c3e96d20b41da8c12b3b22833a867afcdca2a1ddda0154c3d3571ec16`
- Body SHA-256: `115171b56b0858a8873f4c5a08e7ee4f68c893863ce4b24447e651ed2559406e`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 1 |
| `compared` | 2 |
| `conflict` | 2 |

## Findings

  - parthenope_jhaveri               COMPARED(chi2=529/900 dimensionless)  [assumptions=6, ontology=1]
  - parthenope_poulin                COMPARED(chi2=169/81 dimensionless)  [assumptions=7, ontology=1]
  - primat_jhaveri                   CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_jhaveri]; joint chi2 >= 1498246258423690000/163273459938922681  [assumptions=7, ontology=1]
  - primat_poulin                    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_poulin]; joint chi2 >= 4327876739560000/258884077123201  [assumptions=7, ontology=1]
  - release_tests_share_cooke        BLOCKED(UnknownDatasetDependence): `mossa_2020_bbn_baryon_density` and `cooke_minus_poulin` both read the literal value of `cooke_2018_dh`, so the joint comparison would count it twice  [assumptions=10, ontology=1]
