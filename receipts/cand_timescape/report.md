# Plumb Receipt: `ladder/candidates/cand_timescape.plumb`

- Attempt: `attempt-3a15f8b9977e5b61a40ba6c6cba89146c21a2021e130bb36e08d9f26acd2458a`
- Target: `ladder/candidates/cand_timescape.plumb`
- IR SHA-256: `50e84aeeab41c776790ac3b2b09e6c01c696bd3746b2b5285a758b8e7438208f`
- Inputs SHA-256: `7b1d3df89220f10a31513b9c70a21a36e5e4d60f4c35ad28621eeb5017ca5ba1`
- Body SHA-256: `9f8c1094da5ad95ef50bc6be59099b905edb6a2f79d04c64d593a635026c8d0e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=1, price=1

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 1 |
| `unassessed` | 1 |

## Findings

  - hubble.t0_core_audit::core       BLOCKED(IncompatibleConditioning): `shoes_2022_h0` is conditioned on `shoes_cepheid_sn_ladder` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=16, ontology=5]
  - native_r22                       UNASSESSED(NoCatalogueEntry): Native 3492 by 47 GLS fit and projection certificate  [assumptions=0, ontology=0]
