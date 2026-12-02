# Plumb Receipt: `ladder/candidates/cand_modified_recomb.plumb`

- Attempt: `attempt-abe7e807098484cc1b4388a5d62d16de74698bc1148e5d09766a0968d7511580`
- Target: `ladder/candidates/cand_modified_recomb.plumb`
- IR SHA-256: `62253d8a0d8592c219b5a1cd2786dc59e2ae123b75caaea7fbcf3a1f3bd7d69f`
- Inputs SHA-256: `7893b234a72b9b02befe0aa7f107efd003aef090fa926db1d5bb574b4381d8d3`
- Body SHA-256: `af2038296f2c66404bcae1a929ea7f53e8ca9eef066f87bcbf62a07e91170f7d`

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
  - hubble.early_response::full_early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=32, ontology=2]
  - hubble.early_response::geometry  COMPARED(chi2.hi=220833335839116174939376932568724842966415401046541681699/20006965537320517590152872802744532449581178825637625856 dimensionless (~11.037823))  [assumptions=21, ontology=1]
