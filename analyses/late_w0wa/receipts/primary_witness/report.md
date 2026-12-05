# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-4d99b48913d657dab88e02b0ac64da598ac4e604968187f992711e1c8e824650`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `fe8e2001ca35a813e3837e18018c1ca6c5a99c3fc8ad9b4ad5dafe6433c29e59`
- Inputs SHA-256: `40b4ba5c6faca639c0ea6a7fd7f9ee19eb609596849e6bc1ca9d102c0e001f21`
- Body SHA-256: `20eb6d485ef81f068eda01398ee8720956abd7a994c4acd97a6e6c2e01e462f5`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=2, candidate_assumptions=23, price=21
- Also: `vacuous`
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 8 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=27936106877117625297431308504370536645/85070591730234615865843651857942052864 dimensionless (~0.328387))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=108252544686505225313284657592274999705/10633823966279326983230456482242756608 dimensionless (~10.18002))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=72877599876115930611651802024511531910873547/11150372599265311570767859136324180752990208 dimensionless (~6.535889))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1646303299117658341836965566710014106988525390625/411047335499316445744786359201454599278231027712 dimensionless (~4.005143))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=25285924750100157277570779177151370039751/43556142965880123323311949751266331066368 dimensionless (~0.580536))  [assumptions=20, ontology=3]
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

- ontology.cand.cpl_dark_energy

- ontology.cold_dark_matter

- regime.gl8_quadrature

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
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1025200667136299/35184372088832, 8201605337092183/281474976710656] (~[29.137955, 29.137955]))  [assumptions=14, ontology=2]
