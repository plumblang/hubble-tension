# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-83b69ae489625fa922539c858c409d392a10378208587d9850af645c376b68b4`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `800e32bd5ec26665573b19d322095ac9b565fe9d9e0729563e952e251184cae0`
- Inputs SHA-256: `5186105f97a44a02aece1a3e5178ca2fc35d31da66e0b7d62b563d809d2ae2c6`
- Body SHA-256: `f2f838bfd179aec0d6cd7ddf8e9fec3c2e9966efd2f725e81211bd54a333ddf9`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=14, dropped_assumptions=9, candidate_assumptions=13, price=26
- Also: `incomplete`, `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Open Goals

11 open: broken_premise=2  unproved_assumption=9

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` |  | `regime.bbn_equivalent_radiation` (regime_approximation) is not discharged: Constant equivalent radiation at weak freezeout |
| `unproved_assumption` | `regime.cand.nede_acoustics` |  | `regime.cand.nede_acoustics` (regime_approximation) is not discharged: Geometrical diagnostics use standard drag and last-scattering epoch fits. Matching the trigger perturbations, computing recombination and transferring the CMB and BAO likelihoods require separate checks. |
| `unproved_assumption` | `regime.cand.nede_late` |  | `regime.cand.nede_late` (regime_approximation) is not discharged: Matter-plus-Lambda late distances, stellar age and local expansion omit the residual decayed fluid and radiation; comparison to TriggerCLASS is available at the source point. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.fields_central_rates` |  | `regime.fields_central_rates` (regime_approximation) is not discharged: Fields et al., arXiv:1912.01132v1, Eqs. 16–17 and A24, central rates, neutron lifetime 879.4 s and T_CMB = 2.7255 K. Off-pivot sensitivity has no uniform residual certificate. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.pisanti_2021_standard_fit` |  | `regime.pisanti_2021_standard_fit` (regime_approximation) is not discharged: Use the zero-extra-radiation slice of PArthENoPE 2.1, with N_eff = 3.045, neutron lifetime 879.4 s and the nominal Pisanti et al. 2021 rates. |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 5 |
| `conflict` | 2 |

- Assumptions: 0 discharged, 3 postulates, 19 calibration floor, 9 burn-down targets, 63 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=140160993093914817663791897473839535737/21267647932558653966460912964485513216 dimensionless (~6.590338))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=297263741528691906100386041290445693200879/43556142965880123323311949751266331066368 dimensionless (~6.824841))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::deuterium CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_2018_dh]; joint chi2 >= 21196374177448321931439794153872627898751627892730719184393477933052332192085921546836401/1474560000000000000000000000000000000000000000000000000000000000000000000000000000000000  [assumptions=11, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.cold_nede

- regime.pisanti_2021_standard_fit

- stat.abundance_marginal

- std.cosmology.expansion::deuterium::box.b

  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [cooke_2018_dh]: cooke_2018_dh exceeds its budget over the remaining parameter domain  [assumptions=74, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.cold_nede

- regime.pisanti_2021_standard_fit

- stat.abundance_marginal

- std.cosmology.expansion::global_joint::box.b

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1382968076660467/281474976710656, 2765936153321195/562949953421312] (~[4.91329, 4.91329]))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4546304426139753/140737488355328, 2273152213070331/70368744177664] (~[32.303436, 32.303436]))  [assumptions=12, ontology=1]
