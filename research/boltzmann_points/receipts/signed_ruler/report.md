# Plumb Receipt: `analyses/extra_radiation/signed_ruler.plumb`

- Attempt: `attempt-676152a9fb381dae2dbcad5ebee00f5e9d39980e66034dc80e7c520073af2a39`
- Target: `analyses/extra_radiation/signed_ruler.plumb`
- IR SHA-256: `ef1ded7bc36c13033e6a880afae2292e91758dd4d01a5353ad089d95bb823bb4`
- Inputs SHA-256: `83a277ada6f2cf5dfe0aaa97a6d87fff65f5d1d9f421d8e523251735929f85a9`
- Body SHA-256: `642a63217559e3c59114de89af12acb0e9a88e7c72197f27c49a0b452df3bc84`

## External backend point

camb 1.6.5, T3 backend_evaluated, theory `signed_ruler`.

- `ruler` (camb.drag_horizon): 2993/20 Mpc with declared discrepancy 1/1000 and print rounding 1/200 Mpc.

## Open Goals

3 open: unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.low_redshift_flat_matter_lambda` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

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
| `tested_domain` | 11 |

Open premises: `numeric.gl8_quadrature`, `regime.low_redshift_flat_matter_lambda`, `regime.template_near_fiducial`

## Findings

  - baseline.conditional_desi::bao_desi_dr2 COMPARED(chi2=[321178917790160424701/18446744073709551616, 20283096021360364011/1152921504606846976] (~[17.411144, 17.592781]))  [assumptions=17, ontology=1]
