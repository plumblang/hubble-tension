# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-586ebabdf79ec7006a5f76321b81e6605c0118f42cbe3f304c773ea24c72d2b0`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `862bf9dc604e733ec7231b36f7927ee4164831a3158d066ad2450a4a6aaecaff`
- Inputs SHA-256: `a38469eaa543743b62356a1a065e10ddf7766b3ccbe5f99650084d786c5988ae`
- Body SHA-256: `019166270279e5e0bd215778bbd97b410c86276167e3ea29b0ce92ab9fcc3f6b`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=14, dropped_assumptions=15, candidate_assumptions=5, price=30
- Also: `incomplete`, `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.cluster_clock, calibration.pantheon_disjoint, ontology.cold_dark_matter, regime.early_cmb_compression

## Open Goals

11 open: broken_premise=5  unproved_assumption=6

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::age / valcin_2026_gc_age` | `calibration.cluster_clock` | supply a reviewed bridge granting `calibration.cluster_clock` for `valcin_2026_gc_age` |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | supply a reviewed bridge granting `ontology.cold_dark_matter`, `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::clocks / moresco_2020_cc15` | `calibration.cc_bc03`, `regime.stellar_clock` | supply a reviewed bridge granting `calibration.cc_bc03`, `regime.stellar_clock` for `moresco_2020_cc15` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | supply a reviewed bridge granting `calibration.pantheon_disjoint` for `pantheon_plus_disjoint_sn` |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` |  | `regime.bbn_equivalent_radiation` (regime_approximation) is not discharged: Constant equivalent radiation at weak freezeout |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.fields_central_rates` |  | `regime.fields_central_rates` (regime_approximation) is not discharged: Fields et al., arXiv:1912.01132v1, Eqs. 16–17 and A24, central rates, neutron lifetime 879.4 s and T_CMB = 2.7255 K. Off-pivot sensitivity has no uniform residual certificate. |
| `unproved_assumption` | `regime.pisanti_2021_standard_fit` |  | `regime.pisanti_2021_standard_fit` (regime_approximation) is not discharged: Use the zero-extra-radiation slice of PArthENoPE 2.1, with N_eff = 3.045, neutron lifetime 879.4 s and the nominal Pisanti et al. 2021 rates. |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 5 |
| `compared` | 2 |
| `conflict` | 2 |

- Assumptions: 0 discharged, 3 postulates, 18 calibration floor, 6 burn-down targets, 23 tested domain

## Findings

  - std.cosmology.expansion::age     BLOCKED(IncompatibleConditioning): `valcin_2026_gc_age` is conditioned on `stellar_age` requiring `calibration.cluster_clock`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_2018_dh]; joint chi2 >= 14332221766329581282116830677198155734737528161/1474560000000000000000000000000000000000000000  [assumptions=5, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.axion_fluid

- regime.pisanti_2021_standard_fit

- stat.abundance_marginal

- std.cosmology.expansion::deuterium::box.b

  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [cooke_2018_dh]: cooke_2018_dh exceeds its budget over the remaining parameter domain  [assumptions=20, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.primordial_deuterium_fit

- ontology.cand.axion_fluid

- regime.pisanti_2021_standard_fit

- stat.abundance_marginal

- std.cosmology.expansion::global_joint::box.b

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=202942142237816362588415368834420287301/680564733841876926926749214863536422912 dimensionless (~0.298197))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=6, ontology=1]
