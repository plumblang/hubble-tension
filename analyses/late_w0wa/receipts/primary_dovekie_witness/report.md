# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-e5aa1cb8adede334fadf6cf131852a93a745ed261cc2c0f97374862eaae707d0`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `7dc679a54a58894c26ae5ef1bd1913c08c03a82c680ae93f80e565e84e6c418a`
- Inputs SHA-256: `a076103ac93a3e4bd238b7672dffb6a6db8ed3d78e6ddad4fc2078a8f198b61b`
- Body SHA-256: `d6ce144c6081296bd35c72f7b0cda648dd98e5430f4e2fcaec9dd59f4a64aeda`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=5, candidate_assumptions=20, price=25
- Also: `incomplete`, `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: des_offset
- Unsatisfied Conditioning: regime.early_cmb_compression

## Open Goals

9 open: broken_premise=1  unproved_assumption=8

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 7 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 20 |
| `open_premises` | 8 |
| `tested_domain` | 72 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.hyrec_camb_epochs`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=168675403437060402579561487837148394595/340282366920938463463374607431768211456 dimensionless (~0.495692))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=212458707740269146551291259774321617305/21267647932558653966460912964485513216 dimensionless (~9.98976))  [assumptions=21, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2368698807140159554853004310311694139811780289/356811923176489970264571492362373784095686656 dimensionless (~6.638508))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=490854364983941754938438469434983762703/1361129467683753853853498429727072845824 dimensionless (~0.360623))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=15, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=93, ontology=2]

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

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=25569323947340067129852276901419211277863810129/103118645798005601406461161292726023603653443584 dimensionless (~0.24796))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1346540086390353/72057594037927936, 5386160345561441/288230376151711744] (~[0.018687, 0.018687]))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[529582465524697/17592186044416, 8473319448395299/281474976710656] (~[30.103278, 30.103278]))  [assumptions=15, ontology=2]
