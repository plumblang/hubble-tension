# Plumb Receipt: `research/bbn_rates/early_dark_energy.plumb`

- Attempt: `attempt-75e2032cd49a9a73a7ee17e953c439d6b01435a16d2f84bd4425f368bdfdd685`
- Target: `research/bbn_rates/early_dark_energy.plumb`
- IR SHA-256: `3a73a8d5e3de0856895c286dafaba5ac65fce912d2b83ecf9e9474553c5acf97`
- Inputs SHA-256: `8284a48f9175039a1f2d79189abc043cc6fdb9567ab0651ad18cbb66780940a6`
- Body SHA-256: `989dfd79d8d0cdd75bd0b5e6b52cbd6d5cdb91a182e45ed5990aee2e0a1647ce`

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

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.axion_fluid

- primat_jhaveri::fixed.b

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

  - primat_poulin                    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_poulin]; joint chi2 >= 4327876739560000/258884077123201  [assumptions=7, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.axion_fluid

- primat_poulin::box.b

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

  - release_tests_share_cooke        BLOCKED(UnknownDatasetDependence): `mossa_2020_bbn_baryon_density` and `cooke_minus_poulin` both read the literal value of `cooke_2018_dh`, so the joint comparison would count it twice  [assumptions=10, ontology=1]
