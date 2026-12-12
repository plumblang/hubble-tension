# Plumb Receipt: `research/bbn_rates/extra_radiation.plumb`

- Attempt: `attempt-dcd07d34ec3e37a69b20a1ad0a72ff13e1aae475bb3471f38de255e03a0395ae`
- Target: `research/bbn_rates/extra_radiation.plumb`
- IR SHA-256: `313e2e2f61f11e304791668349c0c34f12e5b731b40338bd36ce911cf099908a`
- Inputs SHA-256: `7e7d9690aecd89fd5f35b9eb245e860a18655df11b1b37285222f796ff53467f`
- Body SHA-256: `b6afc57c1b02f6bea8b302f96f0460ef4e6f6f845cd6eecd0fb7c62a9653acce`

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `parthenope_signed_radiation / mossa_2020_bbn_baryon_density` | `regime.mossa_2020_rates` | test against `cooke_2018_dh_for_bbn` instead of `mossa_2020_bbn_baryon_density` (via `supersedes`) |
| `broken_premise` | `primat_changed_weak_history / primat_signed_radiation_dh` | `regime.primat_bbn_history` | grant `regime.primat_bbn_history` through a reviewed prediction or rule for `primat_signed_radiation_dh` |
| `unproved_assumption` | `regime.conserved_baryon_photon_ratio` | `regime` | — |
| `unproved_assumption` | `regime.mossa_2020_rates` | `regime` | — |
| `unproved_assumption` | `regime.primat_bbn_history` | `regime` | — |
| `unproved_assumption` | `regime.primat_grid` | `regime` | — |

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

  - parthenope_signed_radiation      BLOCKED(IncompatibleConditioning): `mossa_2020_bbn_baryon_density` is conditioned on `mossa_d_three_nu` requiring `regime.mossa_2020_rates`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=1]
  - primat_changed_weak_history      BLOCKED(IncompatibleConditioning): `primat_signed_radiation_dh` is conditioned on `primat_at_fixed_cosmology` requiring `regime.primat_bbn_history`, which the model does not grant  by gaussian_ldlt  [assumptions=5, ontology=0]
  - primat_grid_reference            COMPARED(chi2=73918725760000/16455482803729 (~4.492042))  by gaussian_ldlt  [assumptions=5, ontology=0]
  - primat_signed_radiation          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_signed_radiation]; joint chi2 >= 21350719485050761811111803485962554508450625/1585184556652908159747582205200676240822084  by consistency_graph  [assumptions=8, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.thermal_relic

- primat_signed_radiation::fixed.b

- primat_signed_radiation::fixed.neff

- regime.primat_bbn_history

- regime.primat_grid

- stat.abundance_marginal

- stat.primat_rate_mc

