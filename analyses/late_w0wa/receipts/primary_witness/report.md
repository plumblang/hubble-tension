# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-e5f7717896b4d5abb0194d36d918065b15a58d9fc923097c7e8b59322ecefcc6`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `fe8e2001ca35a813e3837e18018c1ca6c5a99c3fc8ad9b4ad5dafe6433c29e59`
- Inputs SHA-256: `40b4ba5c6faca639c0ea6a7fd7f9ee19eb609596849e6bc1ca9d102c0e001f21`
- Body SHA-256: `1ba6dbf952b8f28bf7608cdca452a7ecfa1ff8a7b1d91013f82c5fefa2ce023d`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=223488855016941002379450468034964292993/680564733841876926926749214863536422912 dimensionless (~0.328387))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=72877599876115930611651802024511531903630637/11150372599265311570767859136324180752990208 dimensionless (~6.535889))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1646303299117658341836965566710014106988525390625/411047335499316445744786359201454599278231027712 dimensionless (~4.005143))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=54859517497196409898243166724032743956852236741853607/94497986953695426779196012656664844909183743775735808 dimensionless (~0.580536))  [assumptions=20, ontology=3]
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

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=9291887717902047960276841326430745193776372340507409/42259883689387233748776058801968792131719247540688100 dimensionless (~0.219875))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=19, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1025200667136299/35184372088832, 8201605337092183/281474976710656] (~[29.137955, 29.137955]))  [assumptions=14, ontology=2]
