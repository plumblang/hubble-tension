# Plumb Receipt: `research/bbn_rates/extra_radiation.plumb`

- Attempt: `attempt-f4df8334328f8a72af7bdc4cabc3164b18a5cb873bdddcd772278d3304537575`
- Target: `research/bbn_rates/extra_radiation.plumb`
- IR SHA-256: `9c47a358f5c1238595a97e68433004f7c19f299b043029f716440d6c6e569294`
- Inputs SHA-256: `9fe3b90409ae2df05caec8cae2c195b60e9f5975c2434bc9eff8eff3d9131435`
- Body SHA-256: `ce8f4a91f868fcdd9dfd41c4c54f839289d6bd6779745f83459a7e5602c00878`

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `parthenope_signed_radiation / mossa_2020_bbn_baryon_density` | `regime.mossa_2020_rates` | test against `cooke_2018_dh_for_bbn` instead of `mossa_2020_bbn_baryon_density` (via `supersedes`) |
| `broken_premise` | `primat_changed_weak_history / primat_signed_radiation_dh` | `regime.primat_bbn_history` | grant `regime.primat_bbn_history` through a reviewed prediction or rule for `primat_signed_radiation_dh` |
| `unproved_assumption` | `regime.conserved_baryon_photon_ratio` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.mossa_2020_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.primat_bbn_history` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.primat_grid` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 2 |
| `compared` | 1 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 4 |
| `open_premises` | 4 |
| `tested_domain` | 2 |

Open premises: `regime.conserved_baryon_photon_ratio`, `regime.mossa_2020_rates`, `regime.primat_bbn_history`, `regime.primat_grid`

## Findings

  - parthenope_signed_radiation      BLOCKED(IncompatibleConditioning): `mossa_2020_bbn_baryon_density` is conditioned on `mossa_d_three_nu` requiring `regime.mossa_2020_rates`, which the model does not grant  [assumptions=6, ontology=1]
  - primat_changed_weak_history      BLOCKED(IncompatibleConditioning): `primat_signed_radiation_dh` is conditioned on `primat_at_fixed_cosmology` requiring `regime.primat_bbn_history`, which the model does not grant  [assumptions=5, ontology=0]
  - primat_grid_reference            COMPARED(chi2=73918725760000/16455482803729 (~4.492042))  [assumptions=5, ontology=0]
  - primat_signed_radiation          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_signed_radiation]; joint chi2 >= 21350719485050761811111803485962554508450625/1585184556652908159747582205200676240822084  [assumptions=8, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.thermal_relic

- primat_signed_radiation::fixed.b

- primat_signed_radiation::fixed.neff

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

