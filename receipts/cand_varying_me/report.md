# Plumb Receipt: `ladder/candidates/cand_varying_me.plumb`

- Attempt: `attempt-150d4f8dd386992561a046b3f49fc66f78bdd336ec6d388f5c376bf1f4c3acda`
- Target: `ladder/candidates/cand_varying_me.plumb`
- IR SHA-256: `8354ab723da2d28e1e98853a2cf550fa6942ecc0ab3267dcd196ee5750b88afe`
- Inputs SHA-256: `f5035399aa46bc37b70a8b86a875155a9b189b7bf7829e0b33403e4f2ccb92d3`
- Body SHA-256: `c0d8a4839a842d55978e58cd28a6bd28b472dcf23eb053d0730c182182502030`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=0, price=5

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
  - hubble.early_response::geometry  COMPARED(chi2.hi=121036404607872652989380529825856170201291847247711149021/10003482768660258795076436401372266224790589412818812928 dimensionless (~12.099427))  [assumptions=22, ontology=1]
