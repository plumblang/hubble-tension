# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-7eef1f12da31874f02c723128275ee783b468637cedc3d86827f571e37edea9f`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `029ad9f479647d967bf08105d0ce179efb6f240539247d9d3dad87c65eecaf3d`
- Inputs SHA-256: `5f435d2de65e388870e0fcfa268069cc0bd5d95d0b5a85aa9ad27114e56ca28c`
- Body SHA-256: `90898cdebe60ad14549cb9b192315c86cba30b81117d984c05bbfdf1e33bbecd`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=4, price=17
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_2026_duality_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=7, ontology=2]
