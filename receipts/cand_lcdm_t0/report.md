# Plumb Receipt: `ladder/candidates/cand_lcdm_t0.plumb`

- Attempt: `attempt-17139acb1c4a775db2186151b4f97ad0bb5297c847f15347bc1e080a5c50c420`
- Target: `ladder/candidates/cand_lcdm_t0.plumb`
- IR SHA-256: `87218b32aa7b8944b06facb925c11f290ac01d81b79ef0ca8cee212d27bf0522`
- Inputs SHA-256: `cd9f4ce714a7afdc73328216de89d47b406809b2c0ae99e6e7c8c41b1a847006`
- Body SHA-256: `13e8f324ab7d1aa5259a5000beaf6fe9f4e18b1b7c2baf5792d407cee06c1282`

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

  - hubble.t0_core_audit::core       BLOCKED(IncompatibleConditioning): `shoes_2022_h0` is conditioned on `shoes_cepheid_sn_ladder` requiring `calibration.shoes_2022_baseline`, which the model does not grant; candidate `reference_background.cosmo.hubble_constant` asserts it, but candidate grants carry no authority under audit  [assumptions=17, ontology=5]
  - native_r22                       UNASSESSED(NoCatalogueEntry): Native 3492 by 47 GLS fit and projection certificate  [assumptions=0, ontology=0]
