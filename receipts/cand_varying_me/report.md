# Plumb Receipt: `ladder/candidates/cand_varying_me.plumb`

- Attempt: `attempt-1b2098c2e5d4`
- Target: `ladder/candidates/cand_varying_me.plumb`
- IR SHA-256: `1b2098c2e5d4f4b9dcb5c33de197f06fcdcd5749cc9d77fdb8f2552051dcd716`
- Inputs SHA-256: `212d072b12e07c9c6790a7ca334a774632f02f8161e97e555a8fa343c311f091`
- Body SHA-256: `0ac8e09d1a65c9f547e866ca95ea1e2fe3656e90105d6fc0078a8222f8e0c6c2`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 1 |
| `compared` | 1 |
| `unassessed` | 1 |

## Findings

  - high_ell                         UNASSESSED(NoCatalogueEntry): Model-specific temperature and polarization damping-tail likelihood  [assumptions=0, ontology=0]
  - hubble.early_response::full_early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=31, ontology=2]
  - hubble.early_response::geometry  COMPARED(chi2.hi=484148723287818081402626148098304588000955191290497769101/40013931074641035180305745605489064899162357651275251712 dimensionless (~12.099504))  [assumptions=22, ontology=1]
