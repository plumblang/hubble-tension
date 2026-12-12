# Plumb Receipt: `analyses/varying_electron_mass/drag_point.plumb`

- Attempt: `attempt-fe2b2e660cb90988523d151c16ee3b5c96399153c1fdbe5d2e69e3c12025b064`
- Target: `analyses/varying_electron_mass/drag_point.plumb`
- IR SHA-256: `8e6dfece8a64af528d95dc67fdd30880d5093eedbf18c474fbf164fc83499585`
- Inputs SHA-256: `ad918dbbec1b8dfa51a9eb0791b6ea17e686ff7de844e8c7c9fcae96bae25471`
- Body SHA-256: `d2bf04e28747698ef38be789ed97dc12bcb422d1e3dcf7dc0daabd981f59acfa`

## External backend point

class v3.4.4, T3 backend_evaluated, theory `act_mass_ruler`.

- `ruler` (class.drag_horizon): 146058847/1000000 Mpc with declared discrepancy 1/500 and print rounding 1/2000000 Mpc.

## Open Goals

3 open: unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `numerical` | — |
| `unproved_assumption` | `regime.low_redshift_flat_matter_lambda` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 2 |
| `open_premises` | 3 |
| `tested_domain` | 4 |

Open premises: `numeric.gl8_quadrature`, `regime.low_redshift_flat_matter_lambda`, `regime.template_near_fiducial`

## Findings

  - baseline.conditional_desi::bao_desi_dr2 COMPARED(chi2=[47901749006657254507/4611686018427387904, 192456367234233113041/18446744073709551616] (~[10.387036, 10.433081]))  by bounded_gaussian  [assumptions=10, ontology=1]
