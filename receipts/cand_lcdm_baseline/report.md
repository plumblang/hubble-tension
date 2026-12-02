# Plumb Receipt: `ladder/candidates/cand_lcdm_baseline.plumb`

- Attempt: `attempt-c121357c87b944751dcd501f17e87f05c1be0c92c40aee245020a222beef6d9e`
- Target: `ladder/candidates/cand_lcdm_baseline.plumb`
- IR SHA-256: `b9bc3c91f228a19727985d205b9f11e296b377eae728fb4d7bcd081d0ecb2af1`
- Inputs SHA-256: `76b22ed6bea05ad19c03357fa66bf9c34a0f77b9a12e27a59e01805f8a2cfd03`
- Body SHA-256: `6307c2b748cc12ce6f9ef840309c397bc01c8bbdf3ca2d997e29f6d998d23029`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=1, dropped_assumptions=0, candidate_assumptions=10, price=5
- Unused Parameters: M_B, Omega_m, r_d

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 1 |
| `unassessed` | 1 |

## Findings

  - dr4                              UNASSESSED(NoCatalogueEntry): Gaia DR4 parallax calibration  [assumptions=0, ontology=0]
  - hubble.h0dn_audit::core          BLOCKED(IncompatibleConditioning): `h0dn_v00` is conditioned on `h0dn_v00_model` requiring `stat.h0dn_gls`, which the model does not grant; candidate `reference_background.cosmo.hubble_constant` asserts it, but candidate grants carry no authority under audit  [assumptions=17, ontology=5]
