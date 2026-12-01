# Plumb Receipt: `ladder/candidates/cand_timescape.plumb`

- Attempt: `attempt-80c025bbec54bb105023178a86b3ed7e16817631d4d9b66ef4fdf034e76419d2`
- Target: `ladder/candidates/cand_timescape.plumb`
- IR SHA-256: `f53a8ec5da217bd31ba6bb5ee5e837d72a0421c7c75986fc5ef5f88950cbb280`
- Inputs SHA-256: `a5f019280f37b08e39c4042ae32bd249ebc94e08ae8b6d0ecd4e4c72c677bace`
- Body SHA-256: `81be06a40be1bf40193af1e978b589ba3865a1e7049ee99d6502be7042ec226f`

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

  - hubble.t0_core_audit::core       BLOCKED(IncompatibleConditioning): `shoes_2022_h0` is conditioned on `shoes_cepheid_sn_ladder` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=15, ontology=4]
  - native_r22                       UNASSESSED(NoCatalogueEntry): Native 3492 by 47 GLS fit and projection certificate  [assumptions=0, ontology=0]
