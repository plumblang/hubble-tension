# Plumb Receipt: `ladder/candidates/cand_lcdm_baseline.plumb`

- Attempt: `attempt-0c905183b8d9`
- Target: `ladder/candidates/cand_lcdm_baseline.plumb`
- IR SHA-256: `0c905183b8d95bac5d3fd3058fcd77d666321af14f72baf435b5dbfdf743305f`
- Inputs SHA-256: `f91428986a3d3979dcb29c759f28589dbd1898e6e32a911ebb4805b760bab8f4`
- Body SHA-256: `772a0e4181825f9092a6a7b62cc147a4fb813d22579b46bbf3e37d4abed9fef5`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 1 |
| `unassessed` | 1 |

## Findings

  - dr4                              UNASSESSED(NoCatalogueEntry): Gaia DR4 parallax calibration  [assumptions=0, ontology=0]
  - hubble.h0dn_audit::core          BLOCKED(IncompatibleConditioning): `h0dn_v00` is conditioned on `h0dn_v00_model` requiring `stat.h0dn_gls`, which the model does not grant; candidate `early_rd_shift.cosmo.hubble_constant` asserts it, but candidate grants carry no authority under audit  [assumptions=16, ontology=4]
