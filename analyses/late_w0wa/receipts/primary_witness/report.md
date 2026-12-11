# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-9deb13afbfb33008edd3f333e9c342649811ac20a84669ba6139584eb2ab5641`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `89f10917073d44b0b75cce62fb79fed13bd1cc63b39c21437d32098d80c5c7c1`
- Inputs SHA-256: `abad301f1e67deba3438c8a949b998fd4fab8153d17c6e78333d4026d8ae6b0d`
- Body SHA-256: `10661567177341917317700057d85560ae003cd7794899398c4d166f93e20d47`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=223488855018712410703378237651987387023/680564733841876926926749214863536422912 dimensionless (~0.328387))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=216505089372880937923968105233101717593/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=72877599876115930611649871185064492562125411/11150372599265311570767859136324180752990208 dimensionless (~6.535889))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1646303299117658341836965566710014106988525390625/411047335499316445744786359201454599278231027712 dimensionless (~4.005143))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=1580370296771840915927074887912119758843/2722258935367507707706996859454145691648 dimensionless (~0.580536))  [assumptions=20, ontology=3]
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
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4100802668545051/140737488355328, 8201605337090243/281474976710656] (~[29.137955, 29.137955]))  [assumptions=14, ontology=2]
