# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-00fb4e817136514027710deb4304d87e3ea7ace293a09284f4a08ff647aaa56c`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `e4e2adef16c252e878c71c1df7b80defe3b70304b4ee90af817495de99b9280c`
- Inputs SHA-256: `7dd7fc48555f5fcbe961798495842586b78e09001de637f2c9eb1f02a7b31a00`
- Body SHA-256: `c3736d95aa8386a103219fe8a40c514e2e4b18bc167dd167c31813568ca489d5`

## Experiment `dovekie_witness`

Theory `late_w0wa_dovekie_at_claim`.
Published fit `popovic`.
Unfixed coordinates `M_B`, `delay`, `des_offset`.
Witness SHA-256 `e8d16efc240a91df81a5cc4a7b7b800d7e53fbd14d92fa8591a224e433da3a93`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_w0wa_dovekie_at_claim  declared_domain`
- singletons `b = 0.022465349108`
- singletons `bc = 0.142010853226`
- singletons `little_h = 0.672258638551`
- singletons `w0 = -0.777274946224`
- singletons `wa = -0.809532967674`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `des_offset in [-1 mag, 1 mag]`
- proposed `M_B = -19.253 mag`
- proposed `b = 0.022465349108`
- proposed `bc = 0.142010853226`
- proposed `delay = 0.3 Gyr`
- proposed `des_offset = -0.05413976 mag`
- proposed `little_h = 0.672258638551`
- proposed `w0 = -0.777274946224`
- proposed `wa = -0.809532967674`
- unused `delay`
- missing premises `calibration.dovekie_split, regime.r22_kinematic_q0j0`
- premises `open=7`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=17, dropped_assumptions=3, candidate_assumptions=20, price=23
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=23  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=3  met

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=106229353870057008519203002302625626199/10633823966279326983230456482242756608 dimensionless (~9.98976))  by consistency_graph  [assumptions=21, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=21, ontology=2]
