# Plumb Receipt: `ladder/candidates/cand_varying_me.plumb`

- Attempt: `attempt-9f1b69974ed73d6b21e13a03641066e525919e8e7fa6a1463fdf90e4bbfd6852`
- Target: `ladder/candidates/cand_varying_me.plumb`
- IR SHA-256: `1b2098c2e5d4f4b9dcb5c33de197f06fcdcd5749cc9d77fdb8f2552051dcd716`
- Inputs SHA-256: `9dc35a0e5236d8dc3eaf005ae26d975a7403e7fcbd8806dcd901e6984aea9440`
- Body SHA-256: `2370f535531f9276ab300c892691892657c1bd0174b96b452402d347ad139c99`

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
  - hubble.early_response::full_early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=31, ontology=2]
  - hubble.early_response::geometry  COMPARED(chi2.hi=121036404607872652989380529825856170201291847247711149021/10003482768660258795076436401372266224790589412818812928 dimensionless (~12.099427))  [assumptions=22, ontology=1]
