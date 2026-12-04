# Plumb Receipt: `research/bbn_rates/extra_radiation.plumb`

- Attempt: `attempt-b34b699ca720046f91f100ecaaa348c007fd0032d6c0df9692508968ddba3a3d`
- Target: `research/bbn_rates/extra_radiation.plumb`
- IR SHA-256: `ede1aa444949c07e6fde81cb3dc529a1b5b75da2b1af5da16d906fa726864acd`
- Inputs SHA-256: `9efa4ac2e1320441a9204f82c469ab58feed97d41878c347a490535d294abcb2`
- Body SHA-256: `774e8b7123965c24bf6c89f9e290f956e57bdbf2ab23238341262f7562aaf482`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 2 |
| `compared` | 1 |
| `conflict` | 1 |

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

