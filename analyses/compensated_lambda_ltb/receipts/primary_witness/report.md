# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-0926d1fa1a7e1242ad4105322ba4a7b5bfb65eb450b2de341f1f8ca3ba9d7474`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `dae1d67c5437355ee777178d8a4af803a1c7a6893e76d8c05ca76a339d6fd9da`
- Inputs SHA-256: `671afa2964a2024d4404cd94cf7c03123175341c2bb535bce1111cdc759fb734`
- Body SHA-256: `9a7c6953ffb7b2d28136c54625e09999e0e38e6e8bdf341d40adf47376f7acb5`

## Experiment `primary_witness`

Theory `compensated_lambda_ltb_at_claim`.
Published fit `camarena_p3`.
Unfixed coordinates `M_B`, `b`, `delay`.
Witness SHA-256 `1c376724ad2d1aecd6a7fbd9405be2f6dae533b234dd544685fee3dcda3179a3`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `compensated_lambda_ltb_at_claim  declared_domain`
- singletons `boundary_redshift = 0.1501731157`
- singletons `central_contrast = -0.0439483394`
- singletons `little_h = 0.684`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.0214, 0.0234]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.391 mag`
- proposed `b = 0.022253`
- proposed `boundary_redshift = 0.1501731157`
- proposed `central_contrast = -0.0439483394`
- proposed `delay = 0.3 Gyr`
- proposed `little_h = 0.684`
- missing premises `calibration.pantheon_disjoint, ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=8`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=21, dropped_assumptions=12, candidate_assumptions=14, price=36
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=36  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=3  met

## Open Goals

11 open: broken_premise=3  unproved_assumption=8

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | grant `calibration.pantheon_disjoint` through a reviewed prediction or rule for `pantheon_plus_disjoint_sn` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.drag_transport` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.exterior_ray` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.shallow_distances` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 3 |
| `compared` | 6 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 17 |
| `open_premises` | 8 |
| `tested_domain` | 54 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.drag_transport`, `regime.cand.exterior_ray`, `regime.cand.shallow_distances`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=128466203852488796531685707983840645555/340282366920938463463374607431768211456 dimensionless (~0.377528))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2183105090504766015467036273791309194207355/348449143727040986586495598010130648530944 dimensionless (~6.265204))  by consistency_graph  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=986236508183151292653129457979144657733154296875/274031556999544297163190906134303066185487351808 dimensionless (~3.598989))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[121247107479675817511/18446744073709551616, 15155888434959477189/2305843009213693952] (~[6.572819, 6.572819]))  by consistency_graph  [assumptions=56, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=151010502545902225707319159021655290837/680564733841876926926749214863536422912 dimensionless (~0.22189))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=1]
