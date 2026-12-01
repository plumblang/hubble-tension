# Plumb Receipt: `ladder/candidates/cand_modified_recomb.plumb`

- Attempt: `attempt-6b64b1c3c35d046ca27e87d8d8c820f080aad692d9a2ec6b946142c91d035c0a`
- Target: `ladder/candidates/cand_modified_recomb.plumb`
- IR SHA-256: `94de020b6feb053a009d40b681c50a0c57cc6cca06e871f71a5ddc28400b7408`
- Inputs SHA-256: `b7ae15157ce6c6667c3e54d0c066561933904e3ca06a35151767db2e594d796f`
- Body SHA-256: `3896821d4dc97314ca09bde68b490b3f1726111aa0f843b88ae5c14da850653b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=0, price=6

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
  - hubble.early_response::geometry  COMPARED(chi2.hi=220833335839116174939376932568724842966415401046541681699/20006965537320517590152872802744532449581178825637625856 dimensionless (~11.037823))  [assumptions=21, ontology=1]
