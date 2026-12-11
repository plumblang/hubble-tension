# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-3ffe87a3a14dc44643109ba4518aa6d7eb7b87a32e3baaf597da4500248ca362`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `7a04c4bffcd37c776f3fc61eb319a8758fe2b55f676a05be634e4a3cc4b33ca3`
- Inputs SHA-256: `a8ef038cd4231c3ab105d2b8f2d6994bb7ab3b713546fa87a0be080c521b2eb1`
- Body SHA-256: `cffa895ef28cb7a2f4024016d15dc72251d4a08d90772201fff32d7fbe08f43b`

## Audit Summary

- Status: `incomplete`
- Next Action: `provide_bridge`
- Complexity: free_parameters=7, numeric_literals=8, dropped_assumptions=11, candidate_assumptions=15, price=26
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

9 open: missing_prediction=2  broken_premise=2  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `missing_prediction` | `std.cosmology.expansion::deuterium / bbn.deuterium_ratio` | `bbn.deuterium_ratio` | predict `bbn.deuterium_ratio` from `late_w0wa` |
| `missing_prediction` | `std.cosmology.expansion::helium / bbn.helium_mass_fraction` | `bbn.helium_mass_fraction` | predict `bbn.helium_mass_fraction` from `late_w0wa` |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 5 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 5 |
| `tested_domain` | 31 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=141467464170609916829424830385812477471/2722258935367507707706996859454145691648 dimensionless (~0.051967))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4761692516779908845608328170429691156733389/696898287454081973172991196020261297061888 dimensionless (~6.832694))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[212502112379744837299/4611686018427387904, 425004224759489674599/9223372036854775808] (~[46.07905, 46.07905]))  [assumptions=42, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2022197701471563/70368744177664, 8088790805886391/281474976710656] (~[28.737158, 28.737158]))  [assumptions=12, ontology=2]
