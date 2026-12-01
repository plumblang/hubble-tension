# Plumb Receipt: `ladder/candidates/cand_lcdm_t0.plumb`

- Attempt: `attempt-8d72a71a903585f4e3ec80cafff99ff3ad9f8f37193639b9c8ad5645a8a79883`
- Target: `ladder/candidates/cand_lcdm_t0.plumb`
- IR SHA-256: `5d11bd0d67c3539112f31a6137745794d1791e50e96cd5292dd161bdbd740513`
- Inputs SHA-256: `a33b18cad1fac0664746981bcb0ebe1b7f981ab3c1c20a22a6cc6198f9035d99`
- Body SHA-256: `ee9aa742ddcf2fc0d1a50dd73201fd77ab52af0be9a0cecf83cd21560a55d77c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=1, dropped_assumptions=0, candidate_assumptions=9, price=5
- Unused Parameters: M_B, Omega_m, r_d

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 1 |
| `unassessed` | 1 |

## Findings

  - hubble.t0_core_audit::core       BLOCKED(IncompatibleConditioning): `shoes_2022_h0` is conditioned on `shoes_cepheid_sn_ladder` requiring `calibration.shoes_2022_baseline`, which the model does not grant; candidate `early_rd_shift.cosmo.hubble_constant` asserts it, but candidate grants carry no authority under audit  [assumptions=16, ontology=4]
  - native_r22                       UNASSESSED(NoCatalogueEntry): Native 3492 by 47 GLS fit and projection certificate  [assumptions=0, ontology=0]
