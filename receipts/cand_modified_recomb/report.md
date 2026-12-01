# Plumb Receipt: `ladder/candidates/cand_modified_recomb.plumb`

- Attempt: `attempt-94de020b6feb`
- Target: `ladder/candidates/cand_modified_recomb.plumb`
- IR SHA-256: `94de020b6feb053a009d40b681c50a0c57cc6cca06e871f71a5ddc28400b7408`
- Inputs SHA-256: `c70ac80dc49edeee46338744158f84da312d41cb4825fb50bc481367b72c8c7f`
- Body SHA-256: `3c22a311211ac55474cffb4b9d835e4357f21f813ad0bc3ee892f658016d24b4`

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
  - hubble.early_response::geometry  COMPARED(chi2.hi=27604399520854208179947147657372366766547869473731847881/2500870692165064698769109100343066556197647353204703232 dimensionless (~11.037916))  [assumptions=21, ontology=1]
