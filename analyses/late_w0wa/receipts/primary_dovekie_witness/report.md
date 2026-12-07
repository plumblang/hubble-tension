# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-bfb9727570c1e05abf2298e2612559c70aafb25e1af3623559f81cf333365a34`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `4061a24b3a139480c193bd31d457e86cbc506fabeee51f7a9e78e89ca7746fcb`
- Inputs SHA-256: `96748adae102667da2578f320bb1e0004161cddcdcdcef5c0f26c32c67a07bc3`
- Body SHA-256: `6a70c9e90f9439c2c7e75a9da25ee4ac614ae917bb1de65c3ea4e85bb18c6cc8`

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

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `regime.blackbody_photon_gas` |  | `regime.blackbody_photon_gas` (regime_approximation) is not discharged: The CMB monopole is a Planck spectrum, so its energy density is a_rad * T^4. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.hyrec_camb_epochs` |  | `regime.hyrec_camb_epochs` (regime_approximation) is not discharged: Standard drag and optical-depth epochs from local HyRec-2 fits with CAMB convention offsets |
| `unproved_assumption` | `regime.radiation_matter_drag` |  | `regime.radiation_matter_drag` (regime_approximation) is not discharged: Relativistic neutrinos and negligible early dark energy |
| `unproved_assumption` | `regime.single_momentum_neutrino` |  | `regime.single_momentum_neutrino` (regime_approximation) is not discharged: Relativistic neutrinos in the early sound integral and single-momentum massive species in the distance |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 7 |
| `conflict` | 1 |

- Assumptions: 0 discharged, 3 postulates, 20 calibration floor, 8 burn-down targets, 72 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=168675403437060402579561487837148394595/340282366920938463463374607431768211456 dimensionless (~0.495692))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=106229353870134573275685663659727318215/10633823966279326983230456482242756608 dimensionless (~9.98976))  [assumptions=21, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4737397614280319109706113987381007491146533495/713623846352979940529142984724747568191373312 dimensionless (~6.638508))  [assumptions=16, ontology=2]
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

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=25569323947340067129852276901419211277863810129/103118645798005601406461161292726023603653443584 dimensionless (~0.24796))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1346540086390353/72057594037927936, 2693080172780943/144115188075855872] (~[0.018687, 0.018687]))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[529582465524697/17592186044416, 8473319448397039/281474976710656] (~[30.103278, 30.103278]))  [assumptions=15, ontology=2]
