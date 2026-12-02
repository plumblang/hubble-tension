# Plumb Receipt: `ladder/early_inverse_t1.plumb`

- Attempt: `attempt-fd311071da7a359ef5523a05dedae8b664364dc30c3ca132c7c528bc6b7f8ad0`
- Target: `ladder/early_inverse_t1.plumb`
- IR SHA-256: `70ecb0c998f412fb5df5ffbde5a5ce531bb2a41f9222542445aaf3aa4d58dbe7`
- Inputs SHA-256: `e66800c8ee04f25303571db46573dcbf568428b46b4b9e844563694bc0b33529`
- Body SHA-256: `5521ad29aca48f108e3d25a6f3e47299442c34d5bdce64915430b75eb9686bda`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 40 |
| `blocked` | 4 |
| `compared` | 9 |
| `conditional_result` | 17 |
| `conflict` | 9 |
| `unassessed` | 1 |

## Findings

  - cmb_angle_ceiling                CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - cmb_b_lower                      CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - cmb_b_upper                      CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - cmb_bc_lower                     CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - cmb_bc_upper                     CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - cmb_control                      COMPARED(chi2=[1303489734141/18446744073709551616, 1303498810595/18446744073709551616] (~[7.0662e-8, 7.0663e-8]))  [assumptions=8, ontology=1]
  - cmb_r22_exclusion_band_four      CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=4, ontology=0]
  - cmb_r22_exclusion_band_one       CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=4, ontology=0]
  - cmb_r22_exclusion_band_three     CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=4, ontology=0]
  - cmb_r22_exclusion_band_two       CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=4, ontology=0]
  - curved_me_angle                  CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=3, ontology=0]
  - drag_control                     COMPARED(chi2=[9246878841972579/9223372036854775808, 18493757683945159/18446744073709551616] (~[0.001003, 0.001003]))  [assumptions=10, ontology=4]
  - drag_epoch_box_control           COMPARED(chi2=[0, 315242871689018771/18446744073709551616] (~[0, 0.017089]))  [assumptions=8, ontology=4]
  - early_with_calibrator            COMPARED(chi2.hi=447561987093409514228252014648911388751/21267647932558653966460912964485513216 dimensionless (~21.044263))  [assumptions=23, ontology=2]
  - flat_me_angle                    CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=3, ontology=0]
  - free_neff_geometry_rate_limit    CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=3, ontology=0]
  - free_neff_high_radiation         CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [planck_2018_delta_neff]; joint chi2 >= 66564/7225  [assumptions=6, ontology=2]
  - helium_excess_ceiling            CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=2, ontology=0]
  - helium_geometry_rate_limit       CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=3, ontology=0]
  - helium_high_radiation            CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [aver_2021_yp]; joint chi2 >= 26491609/2890000  [assumptions=5, ontology=0]
  - high_ell                         UNASSESSED(NoCatalogueEntry): Model-specific temperature and polarization damping-tail likelihood  [assumptions=0, ontology=0]
  - inverse_me_ruler                 CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=2, ontology=0]
  - mb_scalar_offset                 COMPARED(chi2=[3222968864083133557/9223372036854775808, 6445937728166267115/18446744073709551616] (~[0.349435, 0.349435]))  [assumptions=7, ontology=0]
  - mb_vector_offset                 COMPARED(chi2=6079688800428/17398626558125 (~0.349435))  [assumptions=7, ontology=0]
  - me_curved_bao                    COMPARED(chi2=[134986912120316034369/9223372036854775808, 269973824246683241275/18446744073709551616] (~[14.63531, 14.63531]))  [assumptions=9, ontology=1]
  - me_flat_large_shift_bao          CONFLICT(DeclaredBudgetExceeded): chi2 = [1053475671871262615301/18446744073709551616, 1053475671889585529845/18446744073709551616] lies outside the declared acceptance budget  [assumptions=14, ontology=1]
  - me_large_coordinate              CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [toda_me_ratio]; joint chi2 >= 47961/2116  [assumptions=5, ontology=1]
  - me_posterior_reuses_bao          BLOCKED(UnknownDatasetDependence): `toda_me_ratio` and `desi_dr2_bao` both read `desi_dr2_values["value"]`, so the joint comparison would count it twice  [assumptions=15, ontology=1]
  - me_standard_coordinate           COMPARED(chi2=6561/2116)  [assumptions=4, ontology=1]
  - modrec_at_local_rate             CONFLICT(DeclaredBudgetExceeded): chi2 = 7396/625 lies outside the declared acceptance budget  [assumptions=3, ontology=0]
  - modrec_posterior_overlaps_dr2    BLOCKED(UnknownDatasetDependence): `act_modrec_rate` and `desi_dr2_overlap_tagged` both read the shared lineage origin `desi_dr1_dr2_shared_tracers_sample`, so the joint comparison would count it twice  [assumptions=14, ontology=1]
  - planck_free_neff_ceiling         CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=1, ontology=0]
  - pmf_at_local_rate                CONFLICT(DeclaredBudgetExceeded): chi2 = 38809/625 lies outside the declared acceptance budget  [assumptions=3, ontology=0]
  - r22_below_cmb_split              CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [r22_magnitude_contrast]; joint chi2 >= 3024993877982723036243629866094145893964401606656/335412551884926834077858046187166994632360986801  [assumptions=9, ontology=0]
  - radiation_response_angle         CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=2, ontology=0]
  - radiation_response_high          CONFLICT(DeclaredBudgetExceeded): chi2 = [1009506172632570595263/18446744073709551616, 1009506172649054384227/18446744073709551616] lies outside the declared acceptance budget  [assumptions=17, ontology=1]
  - radiation_response_low           COMPARED(chi2=[28118759656838189945/2305843009213693952, 224950077258634301703/18446744073709551616] (~[12.194568, 12.194568]))  [assumptions=12, ontology=1]
  - restore_flow_at_same_point       CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [r22_projection]; joint chi2 >= 22209439602735076799987189360434651479/83076749736557242056487941267521536  [assumptions=30, ontology=2]
  - shifted_epochs_cannot_use_act_history BLOCKED(IncompatibleConditioning): `act_modrec_rate` is conditioned on `act_modrec_fit` requiring `regime.act_modrec`, which the model does not grant  [assumptions=3, ontology=0]
  - standard_compression_on_radiation BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=31, ontology=2]
