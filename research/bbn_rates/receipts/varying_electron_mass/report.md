# Plumb Receipt: `research/bbn_rates/varying_electron_mass.plumb`

- Attempt: `attempt-dd9973e844626414a4772b1a37e736f626f348e6d251f746fa6662b37dc7ce84`
- Target: `research/bbn_rates/varying_electron_mass.plumb`
- IR SHA-256: `cb698269002b0113729c478dd07c41783dde9c13721464572d819551d1d71557`
- Inputs SHA-256: `0b197437b67f4f4544daf2d556f8425ba5f0564019d6a52bcb20af7e7eec1cf5`
- Body SHA-256: `7a7f18dd5f9517d7b1ad2039cc0e0a52872a4d77fba9073930c7a82cadd73254`

## Open Goals

4 open: unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.conserved_baryon_photon_ratio` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.mossa_2020_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.primat_bbn_history` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.primat_grid` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `compared` | 1 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 4 |
| `open_premises` | 4 |
| `tested_domain` | 1 |

Open premises: `regime.conserved_baryon_photon_ratio`, `regime.mossa_2020_rates`, `regime.primat_bbn_history`, `regime.primat_grid`

## Findings

  - parthenope_post_bbn_mass         COMPARED(chi2=150113978914201/144000000000000 dimensionless (~1.042458))  [assumptions=6, ontology=1]
  - primat_post_bbn_mass             CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_post_bbn_mass]; joint chi2 >= 76459495388914560691285690000/6508775832706258113100360681  [assumptions=7, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.recombination_mass

- primat_post_bbn_mass::fixed.b

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

