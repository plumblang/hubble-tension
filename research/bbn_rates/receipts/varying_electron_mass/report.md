# Plumb Receipt: `research/bbn_rates/varying_electron_mass.plumb`

- Attempt: `attempt-aa15fa8f355a408c19c946db0c51159a7cc83c6b064c8d4e298ef599d79bc726`
- Target: `research/bbn_rates/varying_electron_mass.plumb`
- IR SHA-256: `39541c936719a897142a340f60f69458b639dd060fc8e4e94e34295b023106d4`
- Inputs SHA-256: `0ed2aaa48381c9d673e4a891e8f897afc43179fef7b222ec3db65dc580a20499`
- Body SHA-256: `8afd06fe730a8b7b6f1e421885f57a978d340beebce3f5dad63cf852b73b4d7c`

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

