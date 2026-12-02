# Plumb Receipt: `research/bbn_rates/extra_radiation.plumb`

- Attempt: `attempt-f00d6ff56add6012443a7d9461369edbc91fc48d600db33bdaf845916af3d9f8`
- Target: `research/bbn_rates/extra_radiation.plumb`
- IR SHA-256: `0f8a287d3dc76af6ffa3a00bae895a102d45ad08da8f03b635a7cf0096ba0dd3`
- Inputs SHA-256: `ca7656a41e255e62ee2a8ba9a3733d7451b0dde2440edc0452cc628bb6312155`
- Body SHA-256: `3e99a8360ea14e93daf5c6d030400fa06e7aa908d7bdae4a29ee2bac9f3a10af`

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
