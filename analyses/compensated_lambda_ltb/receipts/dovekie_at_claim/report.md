# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-48b29c0dde959a98912bdef282353bfb965f95cce7d1f79f0efba5f4a19203f0`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `55c75e35356ad3e4d2892d7098df3b333932dc75141304a7b872c9a48e7468d1`
- Inputs SHA-256: `b402bcfa0f894a3f84f919877895d6e74a6051f75ad9159a4387ecf5a4a05aab`
- Body SHA-256: `8fbfb01b32ddeae28816a1849ef9983e03734b299a96f06cebed04048771b3a3`

## Experiment `dovekie_at_claim`

Theory `compensated_lambda_ltb_at_claim_dovekie`.
Published fit `camarena_p3`.
Unfixed coordinates `M_B`, `b`, `delay`, `des_offset`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `compensated_lambda_ltb_at_claim_dovekie  declared_domain`
- singletons `boundary_redshift = 0.1501731157`
- singletons `central_contrast = -0.0439483394`
- singletons `little_h = 0.684`
- unprobed `b, M_B, delay, des_offset`
- unused `delay`
- missing premises `calibration.dovekie_split, calibration.shoes_2022_baseline, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=21, dropped_assumptions=11, candidate_assumptions=14, price=36
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=36  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=4  met

## Open Goals

8 open: broken_premise=3  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::dovekie_sn / des_dovekie_split_sn` | `calibration.dovekie_split` | grant `calibration.dovekie_split` through a reviewed prediction or rule for `des_dovekie_split_sn` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.cand.drag_transport` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.exterior_ray` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.shallow_distances` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 11 |
| `open_premises` | 5 |
| `tested_domain` | 8 |

Open premises: `regime.cand.drag_transport`, `regime.cand.exterior_ray`, `regime.cand.shallow_distances`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=1]
