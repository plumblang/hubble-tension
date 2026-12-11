# Hubble proposal audits

Each scope can choose its own witness. Some companions reuse primary observations, so read their verdicts separately.

Joint excluded lists blocks omitted from the joint evaluation because of overlapping data or absorbed shared nuisances.

For each certified conflict, the last column compares its observations with the primary control’s certified conflict subsets and the fitted paper data. Outside-fit means the identified observations were absent from that fit. Shared calibration and unregistered covariance can still couple distinct datasets.

## Conflicts outside the fitted data and the control conflict

Each row groups one published fit and one set of conflicting observations. Repeated audits of the same observations share evidence, including across different fits.

| Observations | Published fit | Audits |
|---|---|---|
| `cooke_2018_dh` | [cold_nede](https://arxiv.org/abs/2006.06686v3) | [cold_nede/parthenope_at_claim](analyses/cold_nede/receipts/parthenope_at_claim/receipt.json) |
| `cooke_2018_dh` | [poulin](https://arxiv.org/html/2505.08051v2) | [early_dark_energy/shoes_parthenope_at_claim](analyses/early_dark_energy/receipts/shoes_parthenope_at_claim/receipt.json) |
| `desi_dr2_bao` | [sn_host_mass_step](https://arxiv.org/abs/2607.24443v2) | [sn_host_mass_step/dovekie_at_claim](analyses/sn_host_mass_step/receipts/dovekie_at_claim/receipt.json), [sn_host_mass_step/h0dn_at_claim](analyses/sn_host_mass_step/receipts/h0dn_at_claim/receipt.json), [sn_host_mass_step/primary_witness](analyses/sn_host_mass_step/receipts/primary_witness/receipt.json) |

## Reference control

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Joint excluded | Conflicting blocks | Conflict core | Conflict lineage |
|---|---|---|---|---|---|---|---|---|
| baseline | primary_box | [contradicted](baseline/receipts/primary_box/receipt.json) | pantheon_plus_disjoint_sn ≥ 100.451 (given the other core budgets) | — | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed | control tension |
| baseline | primary_witness | [contradicted](baseline/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 100.451 (given the other core budgets) | — | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed | control tension |
| baseline | growth | [consistent](baseline/receipts/growth/receipt.json) | ≤ 2.374 | — | — | — | — | — |
| baseline | dovekie | [incomplete](baseline/receipts/dovekie/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| baseline | h0dn | [contradicted](baseline/receipts/h0dn/receipt.json) | conflict | — | — | global_joint | h0dn_v00_h0_mb,planck_pr4_camspec_compressed | shares control data |
| baseline | same_host | [consistent](baseline/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| baseline | duality | [consistent](baseline/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — | — | — |

## Exploratory controls

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Joint excluded | Conflicting blocks | Conflict core | Conflict lineage |
|---|---|---|---|---|---|---|---|---|
| early_dark_energy | primary_box | [incomplete](analyses/early_dark_energy/receipts/primary_box/receipt.json) | [54.428, 54.429] | bao, early | — | — | — | — |
| early_dark_energy | primary_witness | [incomplete](analyses/early_dark_energy/receipts/primary_witness/receipt.json) | [52.843, 52.844] | bao, early | — | — | — | — |
| early_dark_energy | parthenope_at_claim | [incomplete](analyses/early_dark_energy/receipts/parthenope_at_claim/receipt.json) | [55.598, 55.599] | bao, early | — | — | — | — |
| early_dark_energy | shoes_at_claim | [incomplete](analyses/early_dark_energy/receipts/shoes_at_claim/receipt.json) | [3.083, 3.084] | age, bao, clocks, early, sn_shape | — | — | — | — |
| early_dark_energy | shoes_parthenope_at_claim | [contradicted](analyses/early_dark_energy/receipts/shoes_parthenope_at_claim/receipt.json) | cooke_2018_dh ≥ 9.719 (given the other core budgets) | age, bao, clocks, early, sn_shape | — | deuterium, global_joint | cooke_2018_dh | outside control, outside fit |
| early_dark_energy | growth | [incomplete](analyses/early_dark_energy/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| early_dark_energy | growth_at_claim | [incomplete](analyses/early_dark_energy/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| early_dark_energy | dovekie | [incomplete](analyses/early_dark_energy/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| early_dark_energy | dovekie_at_claim | [contradicted](analyses/early_dark_energy/receipts/dovekie_at_claim/receipt.json) | des_dovekie_split_sn ≥ 27.373 | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, outside fit |
| early_dark_energy | h0dn | [incomplete](analyses/early_dark_energy/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| early_dark_energy | h0dn_at_claim | [incomplete](analyses/early_dark_energy/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| early_dark_energy | same_host | [unaffected](analyses/early_dark_energy/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| early_dark_energy | same_host_at_claim | [unaffected](analyses/early_dark_energy/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| early_dark_energy | duality | [incomplete](analyses/early_dark_energy/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| early_dark_energy | duality_at_claim | [incomplete](analyses/early_dark_energy/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| extra_radiation | primary_box | [incomplete](analyses/extra_radiation/receipts/primary_box/receipt.json) | [51.903, 51.904] | bao, early | — | — | — | — |
| extra_radiation | primary_witness | [contradicted](analyses/extra_radiation/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 805.515 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| extra_radiation | positive_box | [incomplete](analyses/extra_radiation/receipts/positive_box/receipt.json) | [52.595, 52.596] | bao, early | — | — | — | — |
| extra_radiation | growth | [incomplete](analyses/extra_radiation/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| extra_radiation | growth_at_claim | [incomplete](analyses/extra_radiation/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| extra_radiation | dovekie | [incomplete](analyses/extra_radiation/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| extra_radiation | dovekie_at_claim | [incomplete](analyses/extra_radiation/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| extra_radiation | h0dn | [incomplete](analyses/extra_radiation/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| extra_radiation | h0dn_at_claim | [incomplete](analyses/extra_radiation/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| extra_radiation | same_host | [consistent](analyses/extra_radiation/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| extra_radiation | same_host_at_claim | [consistent](analyses/extra_radiation/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| extra_radiation | duality | [incomplete](analyses/extra_radiation/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| extra_radiation | duality_at_claim | [incomplete](analyses/extra_radiation/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| late_w0wa | primary_box | [incomplete](analyses/late_w0wa/receipts/primary_box/receipt.json) | [57.558, 57.559] | bao, deuterium, early, helium | — | — | — | — |
| late_w0wa | primary_witness | [contradicted](analyses/late_w0wa/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 358.908 (given the other core budgets) | — | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| late_w0wa | historical_box | [incomplete](analyses/late_w0wa/receipts/historical_box/receipt.json) | [46.079, 46.080] | bao, deuterium, early, helium | — | — | — | — |
| late_w0wa | primary_dovekie_witness | [contradicted](analyses/late_w0wa/receipts/primary_dovekie_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 356.442 (given the other core budgets) | early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| late_w0wa | dovekie_witness | [incomplete](analyses/late_w0wa/receipts/dovekie_witness/receipt.json) | unavailable | dovekie_sn, shoes_mb | — | — | — | — |
| late_w0wa | growth | [incomplete](analyses/late_w0wa/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| late_w0wa | growth_at_claim | [incomplete](analyses/late_w0wa/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| late_w0wa | dovekie | [incomplete](analyses/late_w0wa/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| late_w0wa | dovekie_at_claim | [incomplete](analyses/late_w0wa/receipts/dovekie_at_claim/receipt.json) | [30.970, 30.971] | shoes_mb | — | — | — | — |
| late_w0wa | h0dn | [incomplete](analyses/late_w0wa/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| late_w0wa | h0dn_at_claim | [incomplete](analyses/late_w0wa/receipts/h0dn_at_claim/receipt.json) | ≤ 10.761 | h0dn_local | — | — | — | — |
| late_w0wa | same_host | [unaffected](analyses/late_w0wa/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| late_w0wa | same_host_at_claim | [unaffected](analyses/late_w0wa/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| late_w0wa | duality | [incomplete](analyses/late_w0wa/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| late_w0wa | duality_at_claim | [incomplete](analyses/late_w0wa/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| screened_fifth_force | primary_box | [accommodation](analyses/screened_fifth_force/receipts/primary_box/receipt.json) | [60.622, 60.623] | — | — | — | baseline: pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed | — |
| screened_fifth_force | primary_witness | [accommodation](analyses/screened_fifth_force/receipts/primary_witness/receipt.json) | [56.992, 56.993] | — | — | — | baseline: pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed | — |
| screened_fifth_force | growth | [incomplete](analyses/screened_fifth_force/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| screened_fifth_force | dovekie | [incomplete](analyses/screened_fifth_force/receipts/dovekie/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| screened_fifth_force | h0dn | [incomplete](analyses/screened_fifth_force/receipts/h0dn/receipt.json) | ≤ 15.176 | h0dn_local | — | — | — | — |
| screened_fifth_force | same_host | [consistent](analyses/screened_fifth_force/receipts/same_host/receipt.json) | ≤ 7.852 | — | — | — | — | — |
| screened_fifth_force | duality | [consistent](analyses/screened_fifth_force/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| varying_electron_mass | primary_box | [incomplete](analyses/varying_electron_mass/receipts/primary_box/receipt.json) | [51.814, 51.815] | bao, early | — | — | — | — |
| varying_electron_mass | primary_witness | [contradicted](analyses/varying_electron_mass/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 112.652 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| varying_electron_mass | parthenope_at_claim | [contradicted](analyses/varying_electron_mass/receipts/parthenope_at_claim/receipt.json) | pantheon_plus_disjoint_sn ≥ 112.652 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| varying_electron_mass | growth | [incomplete](analyses/varying_electron_mass/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| varying_electron_mass | growth_at_claim | [incomplete](analyses/varying_electron_mass/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| varying_electron_mass | dovekie | [incomplete](analyses/varying_electron_mass/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| varying_electron_mass | dovekie_at_claim | [contradicted](analyses/varying_electron_mass/receipts/dovekie_at_claim/receipt.json) | des_dovekie_split_sn ≥ 28.356 | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, outside fit |
| varying_electron_mass | h0dn | [incomplete](analyses/varying_electron_mass/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| varying_electron_mass | h0dn_at_claim | [incomplete](analyses/varying_electron_mass/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| varying_electron_mass | same_host | [unaffected](analyses/varying_electron_mass/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| varying_electron_mass | same_host_at_claim | [unaffected](analyses/varying_electron_mass/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| varying_electron_mass | duality | [incomplete](analyses/varying_electron_mass/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| varying_electron_mass | duality_at_claim | [incomplete](analyses/varying_electron_mass/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |

## Ranked corpus analyses

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Joint excluded | Conflicting blocks | Conflict core | Conflict lineage |
|---|---|---|---|---|---|---|---|---|
| cepheid_crowding | primary_box | [incomplete](analyses/cepheid_crowding/receipts/primary_box/receipt.json) | [59.211, 59.212] | ladder | — | — | — | — |
| cepheid_crowding | primary_witness | [incomplete](analyses/cepheid_crowding/receipts/primary_witness/receipt.json) | [56.819, 56.820] | ladder | — | — | — | — |
| cepheid_crowding | fixed_pantheon_template | [accommodation](analyses/cepheid_crowding/receipts/fixed_pantheon_template/receipt.json) | [58.709, 58.710] | — | — | — | baseline: pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed | — |
| cepheid_crowding | growth | [consistent](analyses/cepheid_crowding/receipts/growth/receipt.json) | ≤ 2.374 | — | — | — | — | — |
| cepheid_crowding | growth_at_claim | [consistent](analyses/cepheid_crowding/receipts/growth_at_claim/receipt.json) | ≤ 2.374 | — | — | — | — | — |
| cepheid_crowding | dovekie | [incomplete](analyses/cepheid_crowding/receipts/dovekie/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| cepheid_crowding | dovekie_at_claim | [incomplete](analyses/cepheid_crowding/receipts/dovekie_at_claim/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| cepheid_crowding | h0dn | [incomplete](analyses/cepheid_crowding/receipts/h0dn/receipt.json) | ≤ 15.176 | h0dn_local | — | — | — | — |
| cepheid_crowding | h0dn_at_claim | [incomplete](analyses/cepheid_crowding/receipts/h0dn_at_claim/receipt.json) | ≤ 15.176 | h0dn_local | — | — | — | — |
| cepheid_crowding | same_host | [incomplete](analyses/cepheid_crowding/receipts/same_host/receipt.json) | blocked | paired_hosts | — | — | — | — |
| cepheid_crowding | same_host_at_claim | [incomplete](analyses/cepheid_crowding/receipts/same_host_at_claim/receipt.json) | blocked | paired_hosts | — | — | — | — |
| cepheid_crowding | duality | [consistent](analyses/cepheid_crowding/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| cepheid_crowding | duality_at_claim | [consistent](analyses/cepheid_crowding/receipts/duality_at_claim/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| cold_nede | primary_box | [incomplete](analyses/cold_nede/receipts/primary_box/receipt.json) | [54.323, 54.324] | bao, early | — | — | — | — |
| cold_nede | primary_witness | [incomplete](analyses/cold_nede/receipts/primary_witness/receipt.json) | [55.837, 55.838] | bao, early | — | — | — | — |
| cold_nede | parthenope_at_claim | [contradicted](analyses/cold_nede/receipts/parthenope_at_claim/receipt.json) | cooke_2018_dh ≥ 14.374 (given the other core budgets) | bao, early | — | deuterium, global_joint | cooke_2018_dh | outside control, outside fit |
| cold_nede | growth | [incomplete](analyses/cold_nede/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| cold_nede | growth_at_claim | [incomplete](analyses/cold_nede/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| cold_nede | dovekie | [incomplete](analyses/cold_nede/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| cold_nede | dovekie_at_claim | [incomplete](analyses/cold_nede/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| cold_nede | h0dn | [incomplete](analyses/cold_nede/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| cold_nede | h0dn_at_claim | [incomplete](analyses/cold_nede/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| cold_nede | same_host | [unaffected](analyses/cold_nede/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| cold_nede | same_host_at_claim | [unaffected](analyses/cold_nede/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| cold_nede | duality | [incomplete](analyses/cold_nede/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| cold_nede | duality_at_claim | [incomplete](analyses/cold_nede/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| cold_nede | bbn | [unaffected](analyses/cold_nede/receipts/bbn/receipt.json) | ≤ 1.233 | — | — | — | — | — |
| cold_nede | bbn_at_claim | [unaffected](analyses/cold_nede/receipts/bbn_at_claim/receipt.json) | ≤ 5.771 | — | — | — | — | — |
| compensated_lambda_ltb | primary_box | [incomplete](analyses/compensated_lambda_ltb/receipts/primary_box/receipt.json) | [1.351, 1.352] | bao, clocks, early, sn_shape | — | — | — | — |
| compensated_lambda_ltb | primary_witness | [incomplete](analyses/compensated_lambda_ltb/receipts/primary_witness/receipt.json) | [6.572, 6.573] | bao, early, sn_shape | — | — | — | — |
| compensated_lambda_ltb | growth | [incomplete](analyses/compensated_lambda_ltb/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| compensated_lambda_ltb | growth_at_claim | [incomplete](analyses/compensated_lambda_ltb/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| compensated_lambda_ltb | dovekie | [incomplete](analyses/compensated_lambda_ltb/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| compensated_lambda_ltb | dovekie_at_claim | [incomplete](analyses/compensated_lambda_ltb/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| compensated_lambda_ltb | h0dn | [incomplete](analyses/compensated_lambda_ltb/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| compensated_lambda_ltb | h0dn_at_claim | [incomplete](analyses/compensated_lambda_ltb/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| compensated_lambda_ltb | same_host | [unaffected](analyses/compensated_lambda_ltb/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| compensated_lambda_ltb | same_host_at_claim | [unaffected](analyses/compensated_lambda_ltb/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| compensated_lambda_ltb | duality | [incomplete](analyses/compensated_lambda_ltb/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| compensated_lambda_ltb | duality_at_claim | [incomplete](analyses/compensated_lambda_ltb/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| ide_h_rho_dm | primary_box | [contradicted](analyses/ide_h_rho_dm/receipts/primary_box/receipt.json) | conflict | bao, deuterium, early, helium | — | global_joint | — | unlocalized |
| ide_h_rho_dm | primary_witness | [contradicted](analyses/ide_h_rho_dm/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 284.248 (given the other core budgets) | bao, deuterium, early, helium | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension |
| ide_h_rho_dm | growth | [incomplete](analyses/ide_h_rho_dm/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| ide_h_rho_dm | growth_at_claim | [incomplete](analyses/ide_h_rho_dm/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| ide_h_rho_dm | dovekie | [incomplete](analyses/ide_h_rho_dm/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| ide_h_rho_dm | dovekie_at_claim | [contradicted](analyses/ide_h_rho_dm/receipts/dovekie_at_claim/receipt.json) | des_dovekie_split_sn ≥ 27.812 | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data |
| ide_h_rho_dm | h0dn | [incomplete](analyses/ide_h_rho_dm/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| ide_h_rho_dm | h0dn_at_claim | [incomplete](analyses/ide_h_rho_dm/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| ide_h_rho_dm | same_host | [unaffected](analyses/ide_h_rho_dm/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| ide_h_rho_dm | same_host_at_claim | [unaffected](analyses/ide_h_rho_dm/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| ide_h_rho_dm | duality | [incomplete](analyses/ide_h_rho_dm/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| ide_h_rho_dm | duality_at_claim | [incomplete](analyses/ide_h_rho_dm/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| interacting_vacuum_h_rho_vac | primary_box | [incomplete](analyses/interacting_vacuum_h_rho_vac/receipts/primary_box/receipt.json) | [52.365, 52.366] | bao, early | — | — | — | — |
| interacting_vacuum_h_rho_vac | primary_witness | [contradicted](analyses/interacting_vacuum_h_rho_vac/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 545.072 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension |
| interacting_vacuum_h_rho_vac | zero_coupling | [contradicted](analyses/interacting_vacuum_h_rho_vac/receipts/zero_coupling/receipt.json) | pantheon_plus_disjoint_sn ≥ 598.074 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension |
| interacting_vacuum_h_rho_vac | fluid_uncalibrated | [contradicted](analyses/interacting_vacuum_h_rho_vac/receipts/fluid_uncalibrated/receipt.json) | pantheon_plus_disjoint_sn ≥ 303.551 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| interacting_vacuum_h_rho_vac | fluid_calibrated | [contradicted](analyses/interacting_vacuum_h_rho_vac/receipts/fluid_calibrated/receipt.json) | pantheon_plus_disjoint_sn ≥ 174.038 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| interacting_vacuum_h_rho_vac | growth | [incomplete](analyses/interacting_vacuum_h_rho_vac/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| interacting_vacuum_h_rho_vac | growth_at_claim | [incomplete](analyses/interacting_vacuum_h_rho_vac/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| interacting_vacuum_h_rho_vac | dovekie | [incomplete](analyses/interacting_vacuum_h_rho_vac/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| interacting_vacuum_h_rho_vac | dovekie_at_claim | [incomplete](analyses/interacting_vacuum_h_rho_vac/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| interacting_vacuum_h_rho_vac | h0dn | [incomplete](analyses/interacting_vacuum_h_rho_vac/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| interacting_vacuum_h_rho_vac | h0dn_at_claim | [incomplete](analyses/interacting_vacuum_h_rho_vac/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| interacting_vacuum_h_rho_vac | same_host | [unaffected](analyses/interacting_vacuum_h_rho_vac/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| interacting_vacuum_h_rho_vac | same_host_at_claim | [unaffected](analyses/interacting_vacuum_h_rho_vac/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| interacting_vacuum_h_rho_vac | duality | [incomplete](analyses/interacting_vacuum_h_rho_vac/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| interacting_vacuum_h_rho_vac | duality_at_claim | [incomplete](analyses/interacting_vacuum_h_rho_vac/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| late_g_transition | primary_box | [incomplete](analyses/late_g_transition/receipts/primary_box/receipt.json) | unavailable | age, bao, clocks, deuterium, early, helium, ladder | — | — | — | — |
| late_g_transition | primary_witness | [incomplete](analyses/late_g_transition/receipts/primary_witness/receipt.json) | unavailable | age, bao, clocks, deuterium, early, helium, ladder | — | — | — | — |
| late_g_transition | growth | [incomplete](analyses/late_g_transition/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| late_g_transition | growth_at_claim | [incomplete](analyses/late_g_transition/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| late_g_transition | dovekie | [incomplete](analyses/late_g_transition/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| late_g_transition | dovekie_at_claim | [incomplete](analyses/late_g_transition/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| late_g_transition | h0dn | [incomplete](analyses/late_g_transition/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| late_g_transition | h0dn_at_claim | [incomplete](analyses/late_g_transition/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| late_g_transition | same_host | [incomplete](analyses/late_g_transition/receipts/same_host/receipt.json) | blocked | paired_hosts | — | — | — | — |
| late_g_transition | same_host_at_claim | [incomplete](analyses/late_g_transition/receipts/same_host_at_claim/receipt.json) | blocked | paired_hosts | — | — | — | — |
| late_g_transition | duality | [incomplete](analyses/late_g_transition/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| late_g_transition | duality_at_claim | [incomplete](analyses/late_g_transition/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| local_void_kbc | primary_box | [incomplete](analyses/local_void_kbc/receipts/primary_box/receipt.json) | unavailable | age, bao, clocks, deuterium, early, helium, ladder, sn_shape | — | — | — | — |
| local_void_kbc | primary_witness | [incomplete](analyses/local_void_kbc/receipts/primary_witness/receipt.json) | unavailable | age, bao, clocks, deuterium, early, helium, ladder, sn_shape | — | — | — | — |
| local_void_kbc | growth | [incomplete](analyses/local_void_kbc/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| local_void_kbc | growth_at_claim | [incomplete](analyses/local_void_kbc/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| local_void_kbc | dovekie | [incomplete](analyses/local_void_kbc/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| local_void_kbc | dovekie_at_claim | [incomplete](analyses/local_void_kbc/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| local_void_kbc | h0dn | [incomplete](analyses/local_void_kbc/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| local_void_kbc | h0dn_at_claim | [incomplete](analyses/local_void_kbc/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| local_void_kbc | same_host | [incomplete](analyses/local_void_kbc/receipts/same_host/receipt.json) | blocked | paired_hosts | — | — | — | — |
| local_void_kbc | same_host_at_claim | [incomplete](analyses/local_void_kbc/receipts/same_host_at_claim/receipt.json) | blocked | paired_hosts | — | — | — | — |
| local_void_kbc | duality | [incomplete](analyses/local_void_kbc/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| local_void_kbc | duality_at_claim | [incomplete](analyses/local_void_kbc/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| pmf_baryon_clumping | primary_box | [incomplete](analyses/pmf_baryon_clumping/receipts/primary_box/receipt.json) | [54.428, 54.429] | bao, early | — | — | — | — |
| pmf_baryon_clumping | primary_witness | [contradicted](analyses/pmf_baryon_clumping/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 69.928 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| pmf_baryon_clumping | parthenope_at_claim | [contradicted](analyses/pmf_baryon_clumping/receipts/parthenope_at_claim/receipt.json) | pantheon_plus_disjoint_sn ≥ 69.928 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| pmf_baryon_clumping | growth | [incomplete](analyses/pmf_baryon_clumping/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| pmf_baryon_clumping | growth_at_claim | [incomplete](analyses/pmf_baryon_clumping/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| pmf_baryon_clumping | dovekie | [incomplete](analyses/pmf_baryon_clumping/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| pmf_baryon_clumping | dovekie_at_claim | [contradicted](analyses/pmf_baryon_clumping/receipts/dovekie_at_claim/receipt.json) | des_dovekie_split_sn ≥ 30.015 | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, shares fit inputs |
| pmf_baryon_clumping | h0dn | [incomplete](analyses/pmf_baryon_clumping/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| pmf_baryon_clumping | h0dn_at_claim | [incomplete](analyses/pmf_baryon_clumping/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| pmf_baryon_clumping | same_host | [unaffected](analyses/pmf_baryon_clumping/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| pmf_baryon_clumping | same_host_at_claim | [unaffected](analyses/pmf_baryon_clumping/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| pmf_baryon_clumping | duality | [incomplete](analyses/pmf_baryon_clumping/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| pmf_baryon_clumping | duality_at_claim | [incomplete](analyses/pmf_baryon_clumping/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| pmf_phenomenological_clumping | primary_box | [incomplete](analyses/pmf_phenomenological_clumping/receipts/primary_box/receipt.json) | [54.344, 54.345] | bao, early | — | — | — | — |
| pmf_phenomenological_clumping | primary_witness | [incomplete](analyses/pmf_phenomenological_clumping/receipts/primary_witness/receipt.json) | [53.949, 53.950] | bao, early | — | — | — | — |
| pmf_phenomenological_clumping | growth | [incomplete](analyses/pmf_phenomenological_clumping/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| pmf_phenomenological_clumping | growth_at_claim | [incomplete](analyses/pmf_phenomenological_clumping/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| pmf_phenomenological_clumping | dovekie | [incomplete](analyses/pmf_phenomenological_clumping/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| pmf_phenomenological_clumping | dovekie_at_claim | [contradicted](analyses/pmf_phenomenological_clumping/receipts/dovekie_at_claim/receipt.json) | des_dovekie_split_sn ≥ 31.711 | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data |
| pmf_phenomenological_clumping | h0dn | [incomplete](analyses/pmf_phenomenological_clumping/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| pmf_phenomenological_clumping | h0dn_at_claim | [incomplete](analyses/pmf_phenomenological_clumping/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| pmf_phenomenological_clumping | same_host | [unaffected](analyses/pmf_phenomenological_clumping/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| pmf_phenomenological_clumping | same_host_at_claim | [unaffected](analyses/pmf_phenomenological_clumping/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| pmf_phenomenological_clumping | duality | [incomplete](analyses/pmf_phenomenological_clumping/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| pmf_phenomenological_clumping | duality_at_claim | [incomplete](analyses/pmf_phenomenological_clumping/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| quartic_early_modified_gravity | primary_box | [incomplete](analyses/quartic_early_modified_gravity/receipts/primary_box/receipt.json) | unavailable | age, bao, clocks, deuterium, early, helium, ladder, sn_shape | — | — | — | — |
| quartic_early_modified_gravity | primary_witness | [contradicted](analyses/quartic_early_modified_gravity/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 91.271 (given the other core budgets) | bao, deuterium, early, helium | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| quartic_early_modified_gravity | growth | [incomplete](analyses/quartic_early_modified_gravity/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| quartic_early_modified_gravity | growth_at_claim | [incomplete](analyses/quartic_early_modified_gravity/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| quartic_early_modified_gravity | dovekie | [incomplete](analyses/quartic_early_modified_gravity/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| quartic_early_modified_gravity | dovekie_at_claim | [contradicted](analyses/quartic_early_modified_gravity/receipts/dovekie_at_claim/receipt.json) | des_dovekie_split_sn ≥ 27.634 | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, shares fit inputs |
| quartic_early_modified_gravity | h0dn | [incomplete](analyses/quartic_early_modified_gravity/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| quartic_early_modified_gravity | h0dn_at_claim | [incomplete](analyses/quartic_early_modified_gravity/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| quartic_early_modified_gravity | same_host | [incomplete](analyses/quartic_early_modified_gravity/receipts/same_host/receipt.json) | blocked | paired_hosts | — | — | — | — |
| quartic_early_modified_gravity | same_host_at_claim | [incomplete](analyses/quartic_early_modified_gravity/receipts/same_host_at_claim/receipt.json) | blocked | paired_hosts | — | — | — | — |
| quartic_early_modified_gravity | duality | [incomplete](analyses/quartic_early_modified_gravity/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| quartic_early_modified_gravity | duality_at_claim | [incomplete](analyses/quartic_early_modified_gravity/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| quartic_early_modified_gravity | bbn | [incomplete](analyses/quartic_early_modified_gravity/receipts/bbn/receipt.json) | unavailable | deuterium, helium | — | — | — | — |
| quartic_early_modified_gravity | bbn_at_claim | [incomplete](analyses/quartic_early_modified_gravity/receipts/bbn_at_claim/receipt.json) | unavailable | deuterium, helium | — | — | — | — |
| self_interacting_dark_radiation | primary_box | [incomplete](analyses/self_interacting_dark_radiation/receipts/primary_box/receipt.json) | [57.423, 57.424] | bao, early | — | — | — | — |
| self_interacting_dark_radiation | primary_witness | [contradicted](analyses/self_interacting_dark_radiation/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 303.502 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| self_interacting_dark_radiation | growth | [incomplete](analyses/self_interacting_dark_radiation/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| self_interacting_dark_radiation | growth_at_claim | [incomplete](analyses/self_interacting_dark_radiation/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| self_interacting_dark_radiation | dovekie | [incomplete](analyses/self_interacting_dark_radiation/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| self_interacting_dark_radiation | dovekie_at_claim | [incomplete](analyses/self_interacting_dark_radiation/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| self_interacting_dark_radiation | h0dn | [incomplete](analyses/self_interacting_dark_radiation/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| self_interacting_dark_radiation | h0dn_at_claim | [incomplete](analyses/self_interacting_dark_radiation/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| self_interacting_dark_radiation | same_host | [consistent](analyses/self_interacting_dark_radiation/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| self_interacting_dark_radiation | same_host_at_claim | [consistent](analyses/self_interacting_dark_radiation/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| self_interacting_dark_radiation | duality | [incomplete](analyses/self_interacting_dark_radiation/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| self_interacting_dark_radiation | duality_at_claim | [incomplete](analyses/self_interacting_dark_radiation/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| self_interacting_dark_radiation | bbn | [consistent](analyses/self_interacting_dark_radiation/receipts/bbn/receipt.json) | ≤ 6.634 | — | — | — | — | — |
| self_interacting_dark_radiation | bbn_at_claim | [consistent](analyses/self_interacting_dark_radiation/receipts/bbn_at_claim/receipt.json) | ≤ 0.369 | — | — | — | — | — |
| sign_switching_vacuum | primary_box | [incomplete](analyses/sign_switching_vacuum/receipts/primary_box/receipt.json) | [5.317, 5.318] | bao, clocks, deuterium, early, helium, sn_shape | — | — | — | — |
| sign_switching_vacuum | primary_witness | [contradicted](analyses/sign_switching_vacuum/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 223.689 (given the other core budgets) | bao | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| sign_switching_vacuum | growth | [incomplete](analyses/sign_switching_vacuum/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| sign_switching_vacuum | growth_at_claim | [incomplete](analyses/sign_switching_vacuum/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| sign_switching_vacuum | dovekie | [incomplete](analyses/sign_switching_vacuum/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| sign_switching_vacuum | dovekie_at_claim | [contradicted](analyses/sign_switching_vacuum/receipts/dovekie_at_claim/receipt.json) | des_dovekie_split_sn ≥ 27.669 | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, shares fit inputs |
| sign_switching_vacuum | h0dn | [incomplete](analyses/sign_switching_vacuum/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| sign_switching_vacuum | h0dn_at_claim | [incomplete](analyses/sign_switching_vacuum/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, h0dn_local | — | — | — | — |
| sign_switching_vacuum | same_host | [unaffected](analyses/sign_switching_vacuum/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| sign_switching_vacuum | same_host_at_claim | [unaffected](analyses/sign_switching_vacuum/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| sign_switching_vacuum | duality | [incomplete](analyses/sign_switching_vacuum/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| sign_switching_vacuum | duality_at_claim | [incomplete](analyses/sign_switching_vacuum/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| sn_host_mass_step | primary_box | [incomplete](analyses/sn_host_mass_step/receipts/primary_box/receipt.json) | [22.565, 22.566] | sn_shape | — | — | — | — |
| sn_host_mass_step | primary_witness | [contradicted](analyses/sn_host_mass_step/receipts/primary_witness/receipt.json) | desi_dr2_bao ≥ 25.322, planck_pr4_camspec_compressed ≥ 103.189 | sn_shape | — | bao, early, global_joint | desi_dr2_bao, planck_pr4_camspec_compressed | control tension, outside fit / outside control, outside fit |
| sn_host_mass_step | growth | [consistent](analyses/sn_host_mass_step/receipts/growth/receipt.json) | ≤ 2.374 | — | — | — | — | — |
| sn_host_mass_step | growth_at_claim | [consistent](analyses/sn_host_mass_step/receipts/growth_at_claim/receipt.json) | ≤ 0.229 | — | — | — | — | — |
| sn_host_mass_step | dovekie | [incomplete](analyses/sn_host_mass_step/receipts/dovekie/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| sn_host_mass_step | dovekie_at_claim | [contradicted](analyses/sn_host_mass_step/receipts/dovekie_at_claim/receipt.json) | desi_dr2_bao ≥ 25.322, des_dovekie_split_sn ≥ 34.533 | shoes_mb | — | bao_desi_dr2, dovekie_sn, global_joint | desi_dr2_bao | shares control data, shares fit inputs / outside control, outside fit |
| sn_host_mass_step | h0dn | [contradicted](analyses/sn_host_mass_step/receipts/h0dn/receipt.json) | conflict | — | — | global_joint | h0dn_v00_h0_mb,planck_pr4_camspec_compressed | shares control data |
| sn_host_mass_step | h0dn_at_claim | [contradicted](analyses/sn_host_mass_step/receipts/h0dn_at_claim/receipt.json) | desi_dr2_bao ≥ 25.322, planck_pr4_camspec_compressed ≥ 103.189 | — | — | bao_desi_dr2, early_cmb, global_joint | desi_dr2_bao, planck_pr4_camspec_compressed | control tension, outside fit / outside control, outside fit |
| sn_host_mass_step | same_host | [consistent](analyses/sn_host_mass_step/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| sn_host_mass_step | same_host_at_claim | [consistent](analyses/sn_host_mass_step/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| sn_host_mass_step | duality | [consistent](analyses/sn_host_mass_step/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| sn_host_mass_step | duality_at_claim | [consistent](analyses/sn_host_mass_step/receipts/duality_at_claim/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| timescape | primary_box | [incomplete](analyses/timescape/receipts/primary_box/receipt.json) | [45.241, 45.242] | bao, clocks, deuterium, early, helium | — | — | — | — |
| timescape | primary_witness | [contradicted](analyses/timescape/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 49.458 | bao, clocks, deuterium, early, helium | — | global_joint, sn_shape | — | control tension, shares fit inputs |
| timescape | growth | [incomplete](analyses/timescape/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| timescape | growth_at_claim | [incomplete](analyses/timescape/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| timescape | dovekie | [incomplete](analyses/timescape/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| timescape | dovekie_at_claim | [contradicted](analyses/timescape/receipts/dovekie_at_claim/receipt.json) | des_dovekie_split_sn ≥ 60.939 | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, shares fit inputs |
| timescape | h0dn | [incomplete](analyses/timescape/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| timescape | h0dn_at_claim | [incomplete](analyses/timescape/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| timescape | same_host | [unaffected](analyses/timescape/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| timescape | same_host_at_claim | [unaffected](analyses/timescape/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| timescape | duality | [incomplete](analyses/timescape/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| timescape | duality_at_claim | [incomplete](analyses/timescape/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| wess_zumino_dark_radiation | primary_box | [incomplete](analyses/wess_zumino_dark_radiation/receipts/primary_box/receipt.json) | [54.323, 54.324] | bao, early | — | — | — | — |
| wess_zumino_dark_radiation | primary_witness | [incomplete](analyses/wess_zumino_dark_radiation/receipts/primary_witness/receipt.json) | [53.180, 53.181] | bao, early | — | — | — | — |
| wess_zumino_dark_radiation | growth | [incomplete](analyses/wess_zumino_dark_radiation/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| wess_zumino_dark_radiation | growth_at_claim | [incomplete](analyses/wess_zumino_dark_radiation/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| wess_zumino_dark_radiation | dovekie | [incomplete](analyses/wess_zumino_dark_radiation/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| wess_zumino_dark_radiation | dovekie_at_claim | [contradicted](analyses/wess_zumino_dark_radiation/receipts/dovekie_at_claim/receipt.json) | des_dovekie_split_sn ≥ 27.773 | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, shares fit inputs |
| wess_zumino_dark_radiation | h0dn | [incomplete](analyses/wess_zumino_dark_radiation/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| wess_zumino_dark_radiation | h0dn_at_claim | [incomplete](analyses/wess_zumino_dark_radiation/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| wess_zumino_dark_radiation | same_host | [unaffected](analyses/wess_zumino_dark_radiation/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| wess_zumino_dark_radiation | same_host_at_claim | [unaffected](analyses/wess_zumino_dark_radiation/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| wess_zumino_dark_radiation | duality | [incomplete](analyses/wess_zumino_dark_radiation/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| wess_zumino_dark_radiation | duality_at_claim | [incomplete](analyses/wess_zumino_dark_radiation/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| wess_zumino_dark_radiation | bbn | [unaffected](analyses/wess_zumino_dark_radiation/receipts/bbn/receipt.json) | ≤ 1.233 | — | — | — | — | — |
| wess_zumino_dark_radiation | bbn_at_claim | [unaffected](analyses/wess_zumino_dark_radiation/receipts/bbn_at_claim/receipt.json) | ≤ 1.093 | — | — | — | — | — |
