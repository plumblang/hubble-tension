# Plumb Receipt: `research/bbn_rates/varying_electron_mass.plumb`

- Attempt: `attempt-0cb4077cd953daa05423bf3a35faddfbaf440837754fca94d03f1e8a2d203538`
- Target: `research/bbn_rates/varying_electron_mass.plumb`
- IR SHA-256: `b1a9a35b12632adffdebdcef9371d50653b28ce2dbc706ce0e88e37f9b132a43`
- Inputs SHA-256: `068c9dc568966963dcf9fae1fffd0becca1d5f89c450af7905705dfcb48dc8a4`
- Body SHA-256: `e3f988afde2328a07c1b93f6d941a7f2b8a69cf3f40b6b5f5bc73c53af676bbb`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `compared` | 1 |
| `conflict` | 1 |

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

