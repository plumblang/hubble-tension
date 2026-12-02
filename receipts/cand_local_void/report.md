# Plumb Receipt: `ladder/candidates/cand_local_void.plumb`

- Attempt: `attempt-bb4c6161f47d808f558c045472516d3c900d852e64141e96e1d4fc3f67f2ac90`
- Target: `ladder/candidates/cand_local_void.plumb`
- IR SHA-256: `9245436311237e3ec5070cffc737497f0e4bc50d9f5b5d4d305437ffb9bdedbc`
- Inputs SHA-256: `e6be83c0b3add6d0e3ebe8694ecb160f5c812da26e6732ba67f813d9e5121398`
- Body SHA-256: `255094ab089fe87e1f89527144489075aa08875275e0f9dc9c73fdc1afc1888a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=1, price=0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 1 |
| `unassessed` | 1 |

## Findings

  - hubble.t0_core_audit::core       BLOCKED(IncompatibleConditioning): `shoes_2022_h0` is conditioned on `shoes_cepheid_sn_ladder` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=15, ontology=5]
  - native_r22                       UNASSESSED(NoCatalogueEntry): Native 3492 by 47 GLS fit and projection certificate  [assumptions=0, ontology=0]
