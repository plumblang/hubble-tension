# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-4267d214b731ed770f95a046a891a634968821f200da6c69a2571c8b15efcdfd`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `73e7b4c70475b6325efd5bcf87520efb369ecd43fa8849d548cd125d3e85d703`
- Inputs SHA-256: `244d7432b740b807ed9305aee9bcff117c9c29a93c23ecf6981c22ee500e55f3`
- Body SHA-256: `7fb62a2ef695486b757fb95235084b1347c4b3dbda5e4a71389d073f504b1862`

## Experiment `primary_witness`

Theory `late_w0wa_at_claim`.
Published fit `desi_cpl`.
Unfixed coordinates `M_B`, `delay`.
Witness SHA-256 `779c4083f54bdb0e9e00215d354c60a2f3c9b2af35d0d169d20ff2458986cb20`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_conflict`
- empirical `conflict`
- scope `complete`
- surplus `not_assessed`
- domain `late_w0wa_at_claim  declared_domain`
- singletons `b = 0.02223616255`
- singletons `bc = 0.14127932985`
- singletons `little_h = 0.6751241299`
- singletons `w0 = -0.841069645`
- singletons `wa = -0.6038280614`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.41669312 mag`
- proposed `b = 0.02223616255`
- proposed `bc = 0.14127932985`
- proposed `delay = 0.3 Gyr`
- proposed `little_h = 0.6751241299`
- proposed `w0 = -0.8410696450`
- proposed `wa = -0.6038280614`
- conflicts `std.cosmology.expansion::global_joint`
- premises `open=9`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=17, dropped_assumptions=2, candidate_assumptions=23, price=21
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=21  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=2  met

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=223488855018712410703378237651987387023/680564733841876926926749214863536422912 dimensionless (~0.328387))  by consistency_graph  [assumptions=15, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=216505089372880937923968105233101717593/21267647932558653966460912964485513216 dimensionless (~10.18002))  by consistency_graph  [assumptions=20, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=72877599876115930611649871185064492562125411/11150372599265311570767859136324180752990208 dimensionless (~6.535889))  by consistency_graph  [assumptions=15, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1646303299117658341836965566710014106988525390625/411047335499316445744786359201454599278231027712 dimensionless (~4.005143))  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=1580370296771840915927074887912119758843/2722258935367507707706996859454145691648 dimensionless (~0.580536))  by consistency_graph  [assumptions=20, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  by consistency_graph  [assumptions=95, ontology=3]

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

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=299278206163671827169988766973584735441/1361129467683753853853498429727072845824 dimensionless (~0.219875))  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=19, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4100802668545051/140737488355328, 8201605337090243/281474976710656] (~[29.137955, 29.137955]))  by consistency_graph  [assumptions=14, ontology=2]
