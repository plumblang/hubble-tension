# Plumb Receipt: `ladder/candidates/cand_lcdm_t0.plumb`

- Attempt: `attempt-c48de8b58d2b`
- Target: `ladder/candidates/cand_lcdm_t0.plumb`
- IR SHA-256: `c48de8b58d2b885d2efb0b6d04c357941471ace104eec3d54a32768f2fc5e10a`
- Inputs SHA-256: `d95e389697f9c6e33cdb2ef30859c34e80bd756663e129236234d717f260a9f0`
- Body SHA-256: `c2e4082250918c612558949f35180e3dd0ea7f32afc985aba2f6f0b9645000a6`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 1 |
| `unassessed` | 1 |

## Findings

  - hubble.t0_core_audit::core       BLOCKED(IncompatibleConditioning): `shoes_2022_h0` is conditioned on `shoes_cepheid_sn_ladder` requiring `calibration.shoes_2022_baseline`, which the model does not grant; candidate `early_rd_shift.cosmo.hubble_constant` asserts it, but candidate grants carry no authority under audit  [assumptions=16, ontology=4]
  - native_r22                       UNASSESSED(NoCatalogueEntry): Native 3492 by 47 GLS fit and projection certificate  [assumptions=0, ontology=0]
