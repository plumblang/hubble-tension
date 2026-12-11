# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-62b8f6671e23bd54d77f1b6aa87f496d2196b479aa95c1432143ca91825c56d9`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `b03db4eaef1c5bbdf9ff3068922215538905a1092964888a82da5e562e098ad2`
- Inputs SHA-256: `710752ed5972510f556d55f58cac0ea8c7aebdf0527507b1a670c65c698ba5cf`
- Body SHA-256: `a2fd67585df0fd889fad08d6c6bac5e7b0440b31f2f253ef53eb53eada05d53f`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=168675403438216555808640899779516435449/340282366920938463463374607431768211456 dimensionless (~0.495692))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=106229353870057008519203002302625626199/10633823966279326983230456482242756608 dimensionless (~9.98976))  [assumptions=21, ontology=2]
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
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4236659724197565/140737488355328, 8473319448395277/281474976710656] (~[30.103278, 30.103278]))  [assumptions=15, ontology=2]
