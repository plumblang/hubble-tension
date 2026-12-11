# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-eea7623b87ea2a687115c50f4389e37981aeb34c99f5373c2c68c6e2fbbee3f3`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `e8f726e632098e0e3b4f144c02d9e0e1ca2aac1b7ca849d5fb24b840f26e15e9`
- Inputs SHA-256: `0d1d59a01071daea4be3ac28e70e851bfb55b8d2a2dc0728a448bc6a57c713cd`
- Body SHA-256: `3c5328a2a829976e2ad821d0aa0e5f501ec8ccc4f9f27f5240b9320300909a0d`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=13, price=19
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

8 open: broken_premise=2  unproved_assumption=6

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 6 |
| `tested_domain` | 30 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=343127422943218343786390265801540848561/2722258935367507707706996859454145691648 dimensionless (~0.126045))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=15132031684686076451408787768030250088907/1361129467683753853853498429727072845824 dimensionless (~11.117261))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=163089034203058762492519083157924187355/85070591730234615865843651857942052864 dimensionless (~1.917102))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[970214754965412154341/18446744073709551616, 970214754965412154343/18446744073709551616] (~[52.595447, 52.595447]))  [assumptions=44, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2046172123297951/70368744177664, 8184688493191945/281474976710656] (~[29.077855, 29.077855]))  [assumptions=8, ontology=1]
