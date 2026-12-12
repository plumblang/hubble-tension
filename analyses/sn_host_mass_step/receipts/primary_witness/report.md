# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-b17e3c0738f56b49fc7a4daee86f793a869198cc192311d9e7087e273e9c03da`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `c751510d865453069da839bb034948455a0950c16a580d1db0f8404fffe80837`
- Inputs SHA-256: `e04c86300e2d449722c3eefb905c950e0935b8fb4487e95c29699657f6a2bfbc`
- Body SHA-256: `3716db34c516347f8774d9a8b80f0b7d0cef2b13254f14c6f3b439343112e4df`

## Experiment `primary_witness`

Theory `sn_host_mass_step`.
Published fit `sn_host_mass_step`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`.
Witness SHA-256 `a5284fff2b06d0e899481656957df75d1f031dd4fcebf7341c48be1b976caf3e`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `sn_host_mass_step  fixed_slice`
- fixed `little_h = 0.73264`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.250644038628 mag`
- proposed `b = 0.022389`
- proposed `bc = 0.13983`
- proposed `delay = 0.25 Gyr`
- missing premises `calibration.pantheon_disjoint`
- conflicts `std.cosmology.expansion::bao, std.cosmology.expansion::early, std.cosmology.expansion::global_joint`
- premises `open=11`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=0, numeric_literals=2, dropped_assumptions=2, candidate_assumptions=9, price=4
- Study admission `within_limits`
  - std.cosmology.expansion  price <= 12  actual=4  met
  - std.cosmology.expansion  free_parameters <= 4  actual=0  met

## Open Goals

12 open: broken_premise=1  unproved_assumption=11

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | grant `calibration.pantheon_disjoint` through a reviewed prediction or rule for `pantheon_plus_disjoint_sn` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.linearized_theta_star` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 5 |
| `conflict` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 21 |
| `open_premises` | 11 |
| `tested_domain` | 45 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=168499298227468348307235936604332413529/42535295865117307932921825928971026432 dimensionless (~3.961399))  by consistency_graph  [assumptions=10, ontology=0]
  - std.cosmology.expansion::bao     CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 67318082083559399206682696255985211995/2658455991569831745807614120560689152  by consistency_graph  [assumptions=16, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- numeric.gl8_quadrature

- ontology.cold_dark_matter

- regime.blackbody_photon_gas

- regime.hyrec_camb_epochs

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- regime.template_near_fiducial

- stat.desi_dr2_lya_bao_shift

- stat.gaussian_compressed

- std.cosmology.expansion::bao::box.b

- std.cosmology.expansion::bao::box.bc

- std.cosmology.expansion::bao::box.little_h

  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=20698525633600565133400998632528842979734015/2787593149816327892691964784081045188247552 dimensionless (~7.425232))  by consistency_graph  [assumptions=10, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=384524593647604221505693963306815358681/340282366920938463463374607431768211456 dimensionless (~1.130016))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::early   CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [planck_pr4_camspec_compressed]; joint chi2 >= 67683656021466029000528103792118395283097346307724921772465938104554356156469968289/655916841683280156681209354199305563258234240005492931821568000000000000000000000  by consistency_graph  [assumptions=15, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- ontology.standard_bbn_recombination

- regime.blackbody_photon_gas

- regime.early_cmb_compression

- regime.hyrec_camb_epochs

- regime.linearized_theta_star

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.gaussian_compressed

- std.cosmology.expansion::early::box.b

- std.cosmology.expansion::early::box.bc

- std.cosmology.expansion::early::box.little_h

  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [planck_pr4_camspec_compressed]: the budget projections on b are disjoint  by consistency_graph  [assumptions=71, ontology=2]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- ontology.standard_bbn_recombination

- regime.blackbody_photon_gas

- regime.early_cmb_compression

- regime.hyrec_camb_epochs

- regime.linearized_theta_star

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- stat.gaussian_compressed

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.bc

- std.cosmology.expansion::global_joint::box.little_h

Conflict core enumeration is incomplete.

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=324558208603815608030919166601677354793/1361129467683753853853498429727072845824 dimensionless (~0.238448))  by consistency_graph  [assumptions=10, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[3938041934208755/1152921504606846976, 7876083868417551/2305843009213693952] (~[0.003416, 0.003416]))  by consistency_graph  [assumptions=13, ontology=0]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=0]
