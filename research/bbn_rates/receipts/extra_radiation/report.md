# Plumb Receipt: `research/bbn_rates/extra_radiation.plumb`

- Attempt: `attempt-d64d9247aa1e0b2c0ea7d6265a657abe0bdaee7f5e82330c36fa4c559ef7d67a`
- Target: `research/bbn_rates/extra_radiation.plumb`
- IR SHA-256: `f20289aa7987d08a88288205f897f3563fd3821a7e4dac1c3e8a2595a76c9414`
- Inputs SHA-256: `113f7babbc95815a695b36d254ee5ee9746c96029bface435a0498b418db3a7d`
- Body SHA-256: `4aa0a3ade9194ea73a29feedaa51bc4f5b271d551e974563af984a1666fc4a87`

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
