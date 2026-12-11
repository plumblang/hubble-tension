# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-9c38671b02202f662b7cc5fd64f1e9693c5a7fdcf538857f9cb704db9f08e0c7`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `83fedffceac6459cfa1b5392e53b6871c8dbc923d047cb68b9fc88f4ee75ebe8`
- Inputs SHA-256: `7b998efdde229e88d46cb64b63e7ce6fc334c6fcad536d1e12cf048cd3969986`
- Body SHA-256: `77bf49408be63f3d92298fb37ba069ceff901101bf3e3987e1588dcf65c1586c`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=3, candidate_assumptions=20, price=23
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.dovekie_split, regime.r22_kinematic_q0j0

## Open Goals

9 open: broken_premise=2  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::dovekie_sn / des_dovekie_split_sn` | `calibration.dovekie_split` | grant `calibration.dovekie_split` through a reviewed prediction or rule for `des_dovekie_split_sn` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 14 |
| `open_premises` | 7 |
| `tested_domain` | 24 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.hyrec_camb_epochs`, `regime.r22_kinematic_q0j0`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=106229353870057008519203002302625626199/10633823966279326983230456482242756608 dimensionless (~9.98976))  [assumptions=21, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=21, ontology=2]
