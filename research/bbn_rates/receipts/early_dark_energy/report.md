# Plumb Receipt: `research/bbn_rates/early_dark_energy.plumb`

- Attempt: `attempt-a657cfce639f1997333e06b2a5e306f96426689ff06a957f64796596e84daf22`
- Target: `research/bbn_rates/early_dark_energy.plumb`
- IR SHA-256: `8b1e444ddbb096fdeb2f095ef0a6473dc140684dc382fd115459e9622837b85e`
- Inputs SHA-256: `47acac74c15093b52b4a2372927dca67cab5167c9060a8bf1aea63e1cddca4eb`
- Body SHA-256: `846644333a4527a4d64d6b88466a4f712650fc3e271fa619bb3a7570a4e9344d`

## Open Goals

5 open: missing_data=1  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `missing_data` | `release_tests_share_cooke` |  | supply the empirical input for `release_tests_share_cooke` (unknown_dataset_dependence) |
| `unproved_assumption` | `regime.conserved_baryon_photon_ratio` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.mossa_2020_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.primat_bbn_history` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.primat_grid` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 1 |
| `compared` | 2 |
| `conflict` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 4 |
| `open_premises` | 4 |
| `tested_domain` | 4 |

Open premises: `regime.conserved_baryon_photon_ratio`, `regime.mossa_2020_rates`, `regime.primat_bbn_history`, `regime.primat_grid`

## Findings

  - parthenope_jhaveri               COMPARED(chi2=529/900 dimensionless)  by consistency_graph  [assumptions=6, ontology=1]
  - parthenope_poulin                COMPARED(chi2=169/81 dimensionless)  by consistency_graph  [assumptions=7, ontology=1]
  - primat_jhaveri                   CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_jhaveri]; joint chi2 >= 1498246258423690000/163273459938922681  by consistency_graph  [assumptions=7, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.axion_fluid

- primat_jhaveri::fixed.b

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

  - primat_poulin                    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_poulin]; joint chi2 >= 4327876739560000/258884077123201  by consistency_graph  [assumptions=7, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.axion_fluid

- primat_poulin::box.b

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

  - release_tests_share_cooke        BLOCKED(UnknownDatasetDependence): `mossa_2020_bbn_baryon_density` and `cooke_minus_poulin` both read the literal value of `cooke_2018_dh`, so the joint comparison would count it twice  by consistency_graph  [assumptions=10, ontology=1]
