# Plumb Receipt: `ladder/candidates/cand_lcdm_baseline.plumb`

- Attempt: `attempt-06ef74059586b94b11061191c6418fc4f888b08850fac2a929950de351746622`
- Target: `ladder/candidates/cand_lcdm_baseline.plumb`
- IR SHA-256: `fdd54176df7f5c437b2549f3be9e46ef3ccc6dbcdcf06bb09b881471c5e5ea00`
- Inputs SHA-256: `25299a52fcd16a8565ab29ff6ffaf247625faabf297f0426799b2d34aec32f34`
- Body SHA-256: `6e91a45ad47ba39797b1ed3107b20fd7ddd0d15c6c89359b890da00e33086195`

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

  - dr4                              UNASSESSED(NoCatalogueEntry): Gaia DR4 parallax calibration  [assumptions=0, ontology=0]
  - hubble.h0dn_audit::core          BLOCKED(IncompatibleConditioning): `h0dn_v00` is conditioned on `h0dn_v00_model` requiring `stat.h0dn_gls`, which the model does not grant; candidate `early_rd_shift.cosmo.hubble_constant` asserts it, but candidate grants carry no authority under audit  [assumptions=16, ontology=4]
