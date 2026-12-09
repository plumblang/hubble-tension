# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-c2e8d2d6e754fc637005eb43435b875b276320936bc8213e4fc949d12ce01e27`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `97aac1a325bf6acbafe54194048d2c7cd9c10ce1664f81a1684ebc17f2fe14f7`
- Inputs SHA-256: `6453dc08b3330f2f187af48b2eec925a68a7a71cfb7a7cb4b37aa97cadff1527`
- Body SHA-256: `a0a77a22829177b546313fdac2b6a92f4bb4501ee17acc94b451b5ba598a224f`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=2, candidate_assumptions=23, price=21
- Also: `unaffected`
- Limits Exceeded: limit price <= 12

## Open Goals

9 open: unproved_assumption=9

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 8 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 20 |
| `open_premises` | 9 |
| `tested_domain` | 63 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.hyrec_camb_epochs`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=223488855016941002379442892844838502993/680564733841876926926749214863536422912 dimensionless (~0.328387))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=216505089373010450626488962204219271537/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=72877599876115930611649871185064492562125411/11150372599265311570767859136324180752990208 dimensionless (~6.535889))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1646303299117658341836965566710014106988525390625/411047335499316445744786359201454599278231027712 dimensionless (~4.005143))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=25285924750100157277212514164704509131339/43556142965880123323311949751266331066368 dimensionless (~0.580536))  [assumptions=20, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=95, ontology=3]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.primordial_deuterium_fit

- calibration.primordial_helium_fit

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- numeric.gl8_quadrature

- ontology.cand.cpl_dark_energy

- ontology.cold_dark_matter

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.bc

- std.cosmology.expansion::global_joint::box.little_h

- std.cosmology.expansion::global_joint::box.w0

- std.cosmology.expansion::global_joint::box.wa

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=299278206163671827169988766973584735441/1361129467683753853853498429727072845824 dimensionless (~0.219875))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=19, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1025200667136299/35184372088832, 8201605337090535/281474976710656] (~[29.137955, 29.137955]))  [assumptions=14, ontology=2]
