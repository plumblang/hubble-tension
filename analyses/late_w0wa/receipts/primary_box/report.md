# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-613d500360c38180cab30377184b6efb4597e42ace416d677e809639490333b8`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `b8db841fe35c2e5c578858506e70c41e51b60770cfc60b280e2b72e9866c25e4`
- Inputs SHA-256: `12276a99ebfc6799d3d49604eb8dcedfdf1a85f21e2236cca44036c3b8862d1b`
- Body SHA-256: `e5a55012f249f31ce485c4c1c4370babc6446d750072beaa4f9c74f97435233d`

## Audit Summary

- Status: `incomplete`
- Next Action: `provide_bridge`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=11, candidate_assumptions=12, price=28
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=239206798073575086619129032098760104357/42535295865117307932921825928971026432 dimensionless (~5.623725))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1291829747371552779479224594056243694690387/87112285931760246646623899502532662132736 dimensionless (~14.829478))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[132720231985831079783/2305843009213693952, 1061761855886648638267/18446744073709551616] (~[57.558226, 57.558226]))  [assumptions=46, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[283188124960461/8796093022208, 4531009999367453/140737488355328] (~[32.194762, 32.194762]))  [assumptions=13, ontology=2]
