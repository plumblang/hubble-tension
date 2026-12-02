# Plumb Receipt: `research/bbn_rates/extra_radiation.plumb`

- Attempt: `attempt-ff08814068fb39874bff12612e014fcce82bcd40ca68cd541aa886dc31e40a7c`
- Target: `research/bbn_rates/extra_radiation.plumb`
- IR SHA-256: `05616b3e81fd5cc081f5440aee664d6e7e5de204380be44daf0bfe3e409de0dc`
- Inputs SHA-256: `5b31e862f54b5186c066294b9656d9d27eb85fb0008a60357266085116ed23cb`
- Body SHA-256: `ae0ad6d74673cd3bc2699f2eb405c9896a83b0c5f969d712190e14f433cd9ca2`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 2 |
| `compared` | 1 |
| `conflict` | 1 |

## Findings

  - parthenope_signed_radiation      BLOCKED(IncompatibleConditioning): `mossa_2020_bbn_baryon_density` is conditioned on `mossa_d_three_nu` requiring `regime.mossa_2020_rates`, which the model does not grant  [assumptions=7, ontology=1]
  - primat_changed_weak_history      BLOCKED(IncompatibleConditioning): `primat_signed_radiation_dh` is conditioned on `primat_at_fixed_cosmology` requiring `regime.primat_bbn_history`, which the model does not grant  [assumptions=5, ontology=0]
  - primat_grid_reference            COMPARED(chi2=73918725760000/16455482803729 (~4.492042))  [assumptions=5, ontology=0]
  - primat_signed_radiation          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_minus_signed_radiation]; joint chi2 >= 21350719485050761811111803485962554508450625/1585184556652908159747582205200676240822084  [assumptions=8, ontology=1]
