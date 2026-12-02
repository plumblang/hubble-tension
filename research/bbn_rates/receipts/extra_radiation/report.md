# Plumb Receipt: `research/bbn_rates/extra_radiation.plumb`

- Attempt: `attempt-78163aa886c160715110ef2e598d3d430cb65ca98517f03f96172a72416c3b9f`
- Target: `research/bbn_rates/extra_radiation.plumb`
- IR SHA-256: `77676680a6459cb4e48009a23d4da247d5d777bea8fb6898087f6d444f6bb5f1`
- Inputs SHA-256: `4a6c28ab00254411fbe7f1adca4f7311df8186640b952160aea77be0df9f0b7f`
- Body SHA-256: `6b311c0b76244e85bd87d9fda00f21316e3ee89e2258947084435752b1622c7e`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - parthenope_signed_radiation      BLOCKED(IncompatibleConditioning): `mossa_2020_bbn_baryon_density` is conditioned on `mossa_d_three_nu` requiring `regime.mossa_2020_rates`, which the model does not grant  [assumptions=7, ontology=1]
