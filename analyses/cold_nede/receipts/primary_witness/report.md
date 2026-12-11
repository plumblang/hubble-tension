# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-6bf99ef2d29c03964c864b2142e34d2af44bbd5c0184440b948d88bfea7859eb`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `1ffde31b313940c9a75c95a883f79af5b10995b8933d08aff2def74054d9845f`
- Inputs SHA-256: `d8bb8f0ff66f554c8e841896cf601220460b4d9d2b3fb98282922ae96902a2fe`
- Body SHA-256: `b9df9575319278024611b2a12f6ae36f460de8d0ebcb9cf684f69d0569e133ee`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=9, candidate_assumptions=13, price=27
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Open Goals

10 open: broken_premise=2  unproved_assumption=8

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.nede_acoustics` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.nede_late` | `RegimeApproximation` | — |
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
| `open_premises` | 8 |
| `tested_domain` | 63 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.cand.nede_acoustics`, `regime.cand.nede_late`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=140160993094117634335151026831178536223/21267647932558653966460912964485513216 dimensionless (~6.590338))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1189054966114767624401506925446967130896729/174224571863520493293247799005065324265472 dimensionless (~6.824841))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=464144877595969240508332691035020439811/85070591730234615865843651857942052864 dimensionless (~5.455997))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1030019304637803897103/18446744073709551616, 1030019304637803897105/18446744073709551616] (~[55.837458, 55.837458]))  [assumptions=73, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1382968076660467/281474976710656, 5531872306641899/1125899906842624] (~[4.91329, 4.91329]))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4546304426139631/140737488355328, 2273152213069855/70368744177664] (~[32.303436, 32.303436]))  [assumptions=12, ontology=1]
