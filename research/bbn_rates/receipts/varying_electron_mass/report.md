# Plumb Receipt: `research/bbn_rates/varying_electron_mass.plumb`

- Attempt: `attempt-ced89eb1ef1981e66a05135be9f673dd901d90a09031e5bd0af9737cc89ac1f1`
- Target: `research/bbn_rates/varying_electron_mass.plumb`
- IR SHA-256: `12af82084ede3ab5ef9a8e28f53c3e8a5402468481ba217c59fdabb3a4856a2d`
- Inputs SHA-256: `cbe499384c8171cb51ff7c25ef9d949e33ec4b48caff2b76eb6cee19ca07447c`
- Body SHA-256: `3429e1f57931a73ea095a516f9f0b9c0893407c3893cde76ccd6fbd04f6ee98e`

## Open Goals

4 open: unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.conserved_baryon_photon_ratio` | `regime` | — |
| `unproved_assumption` | `regime.mossa_2020_rates` | `regime` | — |
| `unproved_assumption` | `regime.primat_bbn_history` | `regime` | — |
| `unproved_assumption` | `regime.primat_grid` | `regime` | — |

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

  - parthenope_post_bbn_mass         COMPARED(chi2=150113978914201/144000000000000 dimensionless (~1.042458))  by consistency_graph  [assumptions=6, ontology=1]
  - primat_post_bbn_mass             CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_post_bbn_mass]; joint chi2 >= 76459495388914560691285690000/6508775832706258113100360681  by consistency_graph  [assumptions=7, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.recombination_mass

- primat_post_bbn_mass::fixed.b

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

