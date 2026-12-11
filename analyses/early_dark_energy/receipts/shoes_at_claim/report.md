# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-ceb1e4f018a329854587b994059b0a052b6581dd042d71ffb1d8a1d7f1aaab22`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `81283f4d727f6456eaf229993dce7c79eaae10ec775564051e35bd3c11b727bf`
- Inputs SHA-256: `afde532c52407abd49e05bd179d4bf7da5e51d161cb28a26bd23afb53bf8431d`
- Body SHA-256: `2230a4ae52e6d85a19dafd352456ea6139bd0337a6f6f6aee8648ff3bffd6595`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=16, dropped_assumptions=15, candidate_assumptions=5, price=32
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.cluster_clock, calibration.pantheon_disjoint, ontology.cold_dark_matter, regime.early_cmb_compression

## Open Goals

10 open: broken_premise=5  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::age / valcin_2026_gc_age` | `calibration.cluster_clock` | grant `calibration.cluster_clock` through a reviewed prediction or rule for `valcin_2026_gc_age` |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::clocks / moresco_2020_cc15` | `calibration.cc_bc03`, `regime.stellar_clock` | grant `calibration.cc_bc03`, `regime.stellar_clock` through a reviewed prediction or rule for `moresco_2020_cc15` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | grant `calibration.pantheon_disjoint` through a reviewed prediction or rule for `pantheon_plus_disjoint_sn` |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 5 |
| `compared` | 4 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 18 |
| `open_premises` | 5 |
| `tested_domain` | 23 |

Open premises: `regime.bbn_equivalent_radiation`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     BLOCKED(IncompatibleConditioning): `valcin_2026_gc_age` is conditioned on `stellar_age` requiring `calibration.cluster_clock`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=118453155603178864460584594267535757393/42535295865117307932921825928971026432 dimensionless (~2.78482))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[56871625244669579657/18446744073709551616, 28435812622334789829/9223372036854775808] (~[3.083017, 3.083017]))  [assumptions=19, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=202942142237816362588415368834420287301/680564733841876926926749214863536422912 dimensionless (~0.298197))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=6, ontology=1]
