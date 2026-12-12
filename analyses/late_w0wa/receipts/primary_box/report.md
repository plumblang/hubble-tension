# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-b932713534a60594fb42d4f67f9c572bcef6684c7de053495fb4b852a38ae790`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `eccd02ed3f4291497b3b859ebe7a2a5aeb984d00aef341c6d421ac3ece19d4ee`
- Inputs SHA-256: `48cbe3150a58dc365405ffcc38b9db2bc6623f7c1ef4c6fa6ae84586483908fe`
- Body SHA-256: `54017472e35e02a1821bce777ccb3241f536e6ada0f5c8a037bf491c540e704a`

## Experiment `primary_box`

Theory `late_w0wa_prior`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `w0`, `wa_fraction`.

## Audit Summary

- Status: `incomplete`
- Next Action: `provide_bridge`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_w0wa_prior  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.005, 0.1]`
- profiled `cdm in [0.001, 0.99]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.2, 1]`
- profiled `w0 in [-3, 1]`
- profiled `wa_fraction in [0, 1]`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=10, dropped_assumptions=11, candidate_assumptions=12, price=28
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=28  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=7  exceeded

## Open Goals

8 open: missing_prediction=2  broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `missing_prediction` | `std.cosmology.expansion::deuterium / bbn.deuterium_ratio` | `bbn.deuterium_ratio` | predict `bbn.deuterium_ratio` from `late_w0wa_prior` |
| `missing_prediction` | `std.cosmology.expansion::helium / bbn.helium_mass_fraction` | `bbn.helium_mass_fraction` | predict `bbn.helium_mass_fraction` from `late_w0wa_prior` |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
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
| `open_premises` | 4 |
| `tested_domain` | 35 |

Open premises: `numeric.gl8_quadrature`, `regime.early_cmb_compression`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=239206798076651145004000732719617575897/42535295865117307932921825928971026432 dimensionless (~5.623725))  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1291829747371552779479224594056243694690387/87112285931760246646623899502532662132736 dimensionless (~14.829478))  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  by consistency_graph  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1061761855886906400637/18446744073709551616, 8295014499116456255/144115188075855872] (~[57.558226, 57.558226]))  by consistency_graph  [assumptions=46, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  by consistency_graph  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4531009999367913/140737488355328, 2265504999683995/70368744177664] (~[32.194762, 32.194762]))  by consistency_graph  [assumptions=13, ontology=2]
