# Hubble proposal audits

Each scope can choose its own witness. Some companions reuse primary observations, so read their verdicts separately.

Joint excluded lists blocks omitted from the joint evaluation because of overlapping data or absorbed shared nuisances.

For each certified conflict, the last column compares its observations with the primary control’s certified conflict subsets and the fitted paper data. Outside-fit means the identified observations were absent from that fit. Shared calibration and unregistered covariance can still couple distinct datasets.

## Reference control

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Joint excluded | Conflicting blocks | Conflict core | Conflict lineage |
|---|---|---|---|---|---|---|---|---|
| baseline | primary_box | [contradicted](baseline/receipts/primary_box/receipt.json) | pantheon_plus_disjoint_sn ≥ 100.451 (given the other core budgets) | — | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed | control tension |
| baseline | primary_witness | [contradicted](baseline/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 100.451 (given the other core budgets) | — | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed | control tension |
| baseline | growth | [not_contradicted](baseline/receipts/growth/receipt.json) | ≤ 2.374 | — | — | — | — | — |
| baseline | dovekie | [uncovered](baseline/receipts/dovekie/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| baseline | h0dn | [contradicted](baseline/receipts/h0dn/receipt.json) | h0dn_v00_h0_mb ≥ 32.897 (given the other core budgets) | — | — | global_joint | h0dn_v00_h0_mb,planck_pr4_camspec_compressed | shares control data |
| baseline | same_host | [not_contradicted](baseline/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| baseline | duality | [not_contradicted](baseline/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — | — | — |

## Exploratory controls

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Joint excluded | Conflicting blocks | Conflict core | Conflict lineage |
|---|---|---|---|---|---|---|---|---|
| early_dark_energy | primary_box | [uncovered](analyses/early_dark_energy/receipts/primary_box/receipt.json) | [54.428, 54.429] | bao, early | — | — | — | — |
| early_dark_energy | primary_witness | [uncovered](analyses/early_dark_energy/receipts/primary_witness/receipt.json) | [52.843, 52.844] | bao, early | — | — | — | — |
| early_dark_energy | parthenope_at_claim | [uncovered](analyses/early_dark_energy/receipts/parthenope_at_claim/receipt.json) | [55.598, 55.599] | bao, early | — | — | — | — |
| early_dark_energy | shoes_at_claim | [uncovered](analyses/early_dark_energy/receipts/shoes_at_claim/receipt.json) | [3.083, 3.084] | age, bao, clocks, early, sn_shape | — | — | — | — |
| early_dark_energy | shoes_parthenope_at_claim | [contradicted](analyses/early_dark_energy/receipts/shoes_parthenope_at_claim/receipt.json) | conflict | age, bao, clocks, early, sn_shape | — | deuterium, global_joint | cooke_2018_dh | outside control, outside fit |
| early_dark_energy | growth | [uncovered](analyses/early_dark_energy/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| early_dark_energy | growth_at_claim | [uncovered](analyses/early_dark_energy/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| early_dark_energy | dovekie | [uncovered](analyses/early_dark_energy/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| early_dark_energy | dovekie_at_claim | [uncovered](analyses/early_dark_energy/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| early_dark_energy | h0dn | [uncovered](analyses/early_dark_energy/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| early_dark_energy | h0dn_at_claim | [uncovered](analyses/early_dark_energy/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| early_dark_energy | same_host | [vacuous](analyses/early_dark_energy/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| early_dark_energy | same_host_at_claim | [vacuous](analyses/early_dark_energy/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| early_dark_energy | duality | [uncovered](analyses/early_dark_energy/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| early_dark_energy | duality_at_claim | [uncovered](analyses/early_dark_energy/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| extra_radiation | primary_box | [uncovered](analyses/extra_radiation/receipts/primary_box/receipt.json) | unresolved | bao, early | — | — | — | — |
| extra_radiation | primary_witness | [contradicted](analyses/extra_radiation/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 805.515 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| extra_radiation | positive_box | [uncovered](analyses/extra_radiation/receipts/positive_box/receipt.json) | [52.595, 52.596] | bao, early | — | — | — | — |
| extra_radiation | growth | [uncovered](analyses/extra_radiation/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| extra_radiation | growth_at_claim | [uncovered](analyses/extra_radiation/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| extra_radiation | dovekie | [uncovered](analyses/extra_radiation/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| extra_radiation | dovekie_at_claim | [uncovered](analyses/extra_radiation/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| extra_radiation | h0dn | [uncovered](analyses/extra_radiation/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| extra_radiation | h0dn_at_claim | [uncovered](analyses/extra_radiation/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| extra_radiation | same_host | [not_contradicted](analyses/extra_radiation/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| extra_radiation | same_host_at_claim | [not_contradicted](analyses/extra_radiation/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| extra_radiation | duality | [uncovered](analyses/extra_radiation/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| extra_radiation | duality_at_claim | [uncovered](analyses/extra_radiation/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| late_w0wa | primary_box | [uncovered](analyses/late_w0wa/receipts/primary_box/receipt.json) | [57.558, 57.559] | bao, deuterium, early, helium | — | — | — | — |
| late_w0wa | primary_witness | [contradicted](analyses/late_w0wa/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 358.908 (given the other core budgets) | — | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| late_w0wa | historical_box | [uncovered](analyses/late_w0wa/receipts/historical_box/receipt.json) | [46.079, 46.080] | bao, deuterium, early, helium | — | — | — | — |
| late_w0wa | primary_dovekie_witness | [contradicted](analyses/late_w0wa/receipts/primary_dovekie_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 356.442 (given the other core budgets) | early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| late_w0wa | dovekie_witness | [uncovered](analyses/late_w0wa/receipts/dovekie_witness/receipt.json) | unavailable | dovekie_sn, shoes_mb | — | — | — | — |
| late_w0wa | growth | [uncovered](analyses/late_w0wa/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| late_w0wa | growth_at_claim | [uncovered](analyses/late_w0wa/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| late_w0wa | dovekie | [uncovered](analyses/late_w0wa/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| late_w0wa | dovekie_at_claim | [uncovered](analyses/late_w0wa/receipts/dovekie_at_claim/receipt.json) | [30.970, 30.971] | shoes_mb | — | — | — | — |
| late_w0wa | h0dn | [uncovered](analyses/late_w0wa/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| late_w0wa | h0dn_at_claim | [uncovered](analyses/late_w0wa/receipts/h0dn_at_claim/receipt.json) | ≤ 10.761 | h0dn_local | — | — | — | — |
| late_w0wa | same_host | [vacuous](analyses/late_w0wa/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| late_w0wa | same_host_at_claim | [vacuous](analyses/late_w0wa/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| late_w0wa | duality | [uncovered](analyses/late_w0wa/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| late_w0wa | duality_at_claim | [uncovered](analyses/late_w0wa/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| screened_fifth_force | primary_box | [accommodation](analyses/screened_fifth_force/receipts/primary_box/receipt.json) | [60.622, 60.623] | — | — | — | baseline: pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed | — |
| screened_fifth_force | primary_witness | [accommodation](analyses/screened_fifth_force/receipts/primary_witness/receipt.json) | [56.992, 56.993] | — | — | — | baseline: pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed | — |
| screened_fifth_force | growth | [uncovered](analyses/screened_fifth_force/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| screened_fifth_force | dovekie | [uncovered](analyses/screened_fifth_force/receipts/dovekie/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| screened_fifth_force | h0dn | [uncovered](analyses/screened_fifth_force/receipts/h0dn/receipt.json) | ≤ 15.176 | h0dn_local | — | — | — | — |
| screened_fifth_force | same_host | [unresolved](analyses/screened_fifth_force/receipts/same_host/receipt.json) | ≤ 7.852 | — | — | — | — | — |
| screened_fifth_force | duality | [not_contradicted](analyses/screened_fifth_force/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| varying_electron_mass | primary_box | [uncovered](analyses/varying_electron_mass/receipts/primary_box/receipt.json) | [51.814, 51.815] | bao, early | — | — | — | — |
| varying_electron_mass | primary_witness | [contradicted](analyses/varying_electron_mass/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 112.652 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| varying_electron_mass | parthenope_at_claim | [contradicted](analyses/varying_electron_mass/receipts/parthenope_at_claim/receipt.json) | pantheon_plus_disjoint_sn ≥ 112.652 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| varying_electron_mass | growth | [uncovered](analyses/varying_electron_mass/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| varying_electron_mass | growth_at_claim | [uncovered](analyses/varying_electron_mass/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| varying_electron_mass | dovekie | [uncovered](analyses/varying_electron_mass/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| varying_electron_mass | dovekie_at_claim | [contradicted](analyses/varying_electron_mass/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, outside fit |
| varying_electron_mass | h0dn | [uncovered](analyses/varying_electron_mass/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| varying_electron_mass | h0dn_at_claim | [uncovered](analyses/varying_electron_mass/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| varying_electron_mass | same_host | [vacuous](analyses/varying_electron_mass/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| varying_electron_mass | same_host_at_claim | [vacuous](analyses/varying_electron_mass/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| varying_electron_mass | duality | [uncovered](analyses/varying_electron_mass/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| varying_electron_mass | duality_at_claim | [uncovered](analyses/varying_electron_mass/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |

## Ranked corpus analyses

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Joint excluded | Conflicting blocks | Conflict core | Conflict lineage |
|---|---|---|---|---|---|---|---|---|
| cepheid_crowding | primary_box | [uncovered](analyses/cepheid_crowding/receipts/primary_box/receipt.json) | [59.211, 59.212] | ladder | — | — | — | — |
| cepheid_crowding | primary_witness | [uncovered](analyses/cepheid_crowding/receipts/primary_witness/receipt.json) | [56.819, 56.820] | ladder | — | — | — | — |
| cepheid_crowding | fixed_pantheon_template | [accommodation](analyses/cepheid_crowding/receipts/fixed_pantheon_template/receipt.json) | [58.709, 58.710] | — | — | — | baseline: pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed | — |
| cepheid_crowding | growth | [not_contradicted](analyses/cepheid_crowding/receipts/growth/receipt.json) | ≤ 2.374 | — | — | — | — | — |
| cepheid_crowding | growth_at_claim | [not_contradicted](analyses/cepheid_crowding/receipts/growth_at_claim/receipt.json) | ≤ 2.374 | — | — | — | — | — |
| cepheid_crowding | dovekie | [uncovered](analyses/cepheid_crowding/receipts/dovekie/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| cepheid_crowding | dovekie_at_claim | [uncovered](analyses/cepheid_crowding/receipts/dovekie_at_claim/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| cepheid_crowding | h0dn | [uncovered](analyses/cepheid_crowding/receipts/h0dn/receipt.json) | ≤ 15.176 | h0dn_local | — | — | — | — |
| cepheid_crowding | h0dn_at_claim | [uncovered](analyses/cepheid_crowding/receipts/h0dn_at_claim/receipt.json) | ≤ 15.176 | h0dn_local | — | — | — | — |
| cepheid_crowding | same_host | [uncovered](analyses/cepheid_crowding/receipts/same_host/receipt.json) | blocked | paired_hosts | — | — | — | — |
| cepheid_crowding | same_host_at_claim | [uncovered](analyses/cepheid_crowding/receipts/same_host_at_claim/receipt.json) | blocked | paired_hosts | — | — | — | — |
| cepheid_crowding | duality | [not_contradicted](analyses/cepheid_crowding/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| cepheid_crowding | duality_at_claim | [not_contradicted](analyses/cepheid_crowding/receipts/duality_at_claim/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| cold_nede | primary_box | [uncovered](analyses/cold_nede/receipts/primary_box/receipt.json) | [54.323, 54.324] | bao, early | — | — | — | — |
| cold_nede | primary_witness | [uncovered](analyses/cold_nede/receipts/primary_witness/receipt.json) | [55.837, 55.838] | bao, early | — | — | — | — |
| cold_nede | parthenope_at_claim | [contradicted](analyses/cold_nede/receipts/parthenope_at_claim/receipt.json) | conflict | bao, early | — | deuterium, global_joint | cooke_2018_dh | outside control, outside fit |
| cold_nede | growth | [uncovered](analyses/cold_nede/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| cold_nede | growth_at_claim | [uncovered](analyses/cold_nede/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| cold_nede | dovekie | [uncovered](analyses/cold_nede/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| cold_nede | dovekie_at_claim | [uncovered](analyses/cold_nede/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| cold_nede | h0dn | [uncovered](analyses/cold_nede/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| cold_nede | h0dn_at_claim | [uncovered](analyses/cold_nede/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| cold_nede | same_host | [vacuous](analyses/cold_nede/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| cold_nede | same_host_at_claim | [vacuous](analyses/cold_nede/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| cold_nede | duality | [uncovered](analyses/cold_nede/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| cold_nede | duality_at_claim | [uncovered](analyses/cold_nede/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| cold_nede | bbn | [vacuous](analyses/cold_nede/receipts/bbn/receipt.json) | ≤ 1.233 | — | — | — | — | — |
| cold_nede | bbn_at_claim | [vacuous](analyses/cold_nede/receipts/bbn_at_claim/receipt.json) | ≤ 5.771 | — | — | — | — | — |
| compensated_lambda_ltb | primary_box | [uncovered](analyses/compensated_lambda_ltb/receipts/primary_box/receipt.json) | [0.502, 0.503] | bao, clocks, early, sn_shape | — | — | — | — |
| compensated_lambda_ltb | primary_witness | [uncovered](analyses/compensated_lambda_ltb/receipts/primary_witness/receipt.json) | [6.572, 6.573] | bao, early, sn_shape | — | — | — | — |
| compensated_lambda_ltb | growth | [uncovered](analyses/compensated_lambda_ltb/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| compensated_lambda_ltb | growth_at_claim | [uncovered](analyses/compensated_lambda_ltb/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| compensated_lambda_ltb | dovekie | [uncovered](analyses/compensated_lambda_ltb/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| compensated_lambda_ltb | dovekie_at_claim | [uncovered](analyses/compensated_lambda_ltb/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| compensated_lambda_ltb | h0dn | [uncovered](analyses/compensated_lambda_ltb/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| compensated_lambda_ltb | h0dn_at_claim | [uncovered](analyses/compensated_lambda_ltb/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| compensated_lambda_ltb | same_host | [vacuous](analyses/compensated_lambda_ltb/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| compensated_lambda_ltb | same_host_at_claim | [vacuous](analyses/compensated_lambda_ltb/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| compensated_lambda_ltb | duality | [uncovered](analyses/compensated_lambda_ltb/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| compensated_lambda_ltb | duality_at_claim | [uncovered](analyses/compensated_lambda_ltb/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| ide_h_rho_dm | primary_box | [uncovered](analyses/ide_h_rho_dm/receipts/primary_box/receipt.json) | unresolved | bao, deuterium, early, helium | — | — | — | — |
| ide_h_rho_dm | primary_witness | [contradicted](analyses/ide_h_rho_dm/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 284.248 (given the other core budgets) | bao, deuterium, early, helium | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension |
| ide_h_rho_dm | growth | [uncovered](analyses/ide_h_rho_dm/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| ide_h_rho_dm | growth_at_claim | [uncovered](analyses/ide_h_rho_dm/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| ide_h_rho_dm | dovekie | [uncovered](analyses/ide_h_rho_dm/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| ide_h_rho_dm | dovekie_at_claim | [contradicted](analyses/ide_h_rho_dm/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data |
| ide_h_rho_dm | h0dn | [uncovered](analyses/ide_h_rho_dm/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| ide_h_rho_dm | h0dn_at_claim | [uncovered](analyses/ide_h_rho_dm/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| ide_h_rho_dm | same_host | [vacuous](analyses/ide_h_rho_dm/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| ide_h_rho_dm | same_host_at_claim | [vacuous](analyses/ide_h_rho_dm/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| ide_h_rho_dm | duality | [uncovered](analyses/ide_h_rho_dm/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| ide_h_rho_dm | duality_at_claim | [uncovered](analyses/ide_h_rho_dm/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| interacting_vacuum_h_rho_vac | primary_box | [uncovered](analyses/interacting_vacuum_h_rho_vac/receipts/primary_box/receipt.json) | [52.365, 52.366] | bao, early | — | — | — | — |
| interacting_vacuum_h_rho_vac | primary_witness | [contradicted](analyses/interacting_vacuum_h_rho_vac/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 545.072 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension |
| interacting_vacuum_h_rho_vac | zero_coupling | [contradicted](analyses/interacting_vacuum_h_rho_vac/receipts/zero_coupling/receipt.json) | pantheon_plus_disjoint_sn ≥ 598.074 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension |
| interacting_vacuum_h_rho_vac | fluid_uncalibrated | [contradicted](analyses/interacting_vacuum_h_rho_vac/receipts/fluid_uncalibrated/receipt.json) | pantheon_plus_disjoint_sn ≥ 303.551 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| interacting_vacuum_h_rho_vac | fluid_calibrated | [contradicted](analyses/interacting_vacuum_h_rho_vac/receipts/fluid_calibrated/receipt.json) | pantheon_plus_disjoint_sn ≥ 174.038 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| interacting_vacuum_h_rho_vac | growth | [uncovered](analyses/interacting_vacuum_h_rho_vac/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| interacting_vacuum_h_rho_vac | growth_at_claim | [uncovered](analyses/interacting_vacuum_h_rho_vac/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| interacting_vacuum_h_rho_vac | dovekie | [uncovered](analyses/interacting_vacuum_h_rho_vac/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| interacting_vacuum_h_rho_vac | dovekie_at_claim | [uncovered](analyses/interacting_vacuum_h_rho_vac/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| interacting_vacuum_h_rho_vac | h0dn | [uncovered](analyses/interacting_vacuum_h_rho_vac/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| interacting_vacuum_h_rho_vac | h0dn_at_claim | [uncovered](analyses/interacting_vacuum_h_rho_vac/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| interacting_vacuum_h_rho_vac | same_host | [vacuous](analyses/interacting_vacuum_h_rho_vac/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| interacting_vacuum_h_rho_vac | same_host_at_claim | [vacuous](analyses/interacting_vacuum_h_rho_vac/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| interacting_vacuum_h_rho_vac | duality | [uncovered](analyses/interacting_vacuum_h_rho_vac/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| interacting_vacuum_h_rho_vac | duality_at_claim | [uncovered](analyses/interacting_vacuum_h_rho_vac/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| late_g_transition | primary_box | [uncovered](analyses/late_g_transition/receipts/primary_box/receipt.json) | unavailable | age, bao, clocks, deuterium, early, helium, ladder | — | — | — | — |
| late_g_transition | primary_witness | [uncovered](analyses/late_g_transition/receipts/primary_witness/receipt.json) | unavailable | age, bao, clocks, deuterium, early, helium, ladder | — | — | — | — |
| late_g_transition | growth | [uncovered](analyses/late_g_transition/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| late_g_transition | growth_at_claim | [uncovered](analyses/late_g_transition/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| late_g_transition | dovekie | [uncovered](analyses/late_g_transition/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| late_g_transition | dovekie_at_claim | [uncovered](analyses/late_g_transition/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| late_g_transition | h0dn | [uncovered](analyses/late_g_transition/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| late_g_transition | h0dn_at_claim | [uncovered](analyses/late_g_transition/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| late_g_transition | same_host | [uncovered](analyses/late_g_transition/receipts/same_host/receipt.json) | blocked | paired_hosts | — | — | — | — |
| late_g_transition | same_host_at_claim | [uncovered](analyses/late_g_transition/receipts/same_host_at_claim/receipt.json) | blocked | paired_hosts | — | — | — | — |
| late_g_transition | duality | [uncovered](analyses/late_g_transition/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| late_g_transition | duality_at_claim | [uncovered](analyses/late_g_transition/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| local_void_kbc | primary_box | [uncovered](analyses/local_void_kbc/receipts/primary_box/receipt.json) | unavailable | age, bao, clocks, deuterium, early, helium, ladder, sn_shape | — | — | — | — |
| local_void_kbc | primary_witness | [uncovered](analyses/local_void_kbc/receipts/primary_witness/receipt.json) | unavailable | age, bao, clocks, deuterium, early, helium, ladder, sn_shape | — | — | — | — |
| local_void_kbc | growth | [uncovered](analyses/local_void_kbc/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| local_void_kbc | growth_at_claim | [uncovered](analyses/local_void_kbc/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| local_void_kbc | dovekie | [uncovered](analyses/local_void_kbc/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| local_void_kbc | dovekie_at_claim | [uncovered](analyses/local_void_kbc/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| local_void_kbc | h0dn | [uncovered](analyses/local_void_kbc/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| local_void_kbc | h0dn_at_claim | [uncovered](analyses/local_void_kbc/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| local_void_kbc | same_host | [uncovered](analyses/local_void_kbc/receipts/same_host/receipt.json) | blocked | paired_hosts | — | — | — | — |
| local_void_kbc | same_host_at_claim | [uncovered](analyses/local_void_kbc/receipts/same_host_at_claim/receipt.json) | blocked | paired_hosts | — | — | — | — |
| local_void_kbc | duality | [uncovered](analyses/local_void_kbc/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| local_void_kbc | duality_at_claim | [uncovered](analyses/local_void_kbc/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| pmf_baryon_clumping | primary_box | [uncovered](analyses/pmf_baryon_clumping/receipts/primary_box/receipt.json) | [54.428, 54.429] | bao, early | — | — | — | — |
| pmf_baryon_clumping | primary_witness | [contradicted](analyses/pmf_baryon_clumping/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 69.928 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| pmf_baryon_clumping | parthenope_at_claim | [contradicted](analyses/pmf_baryon_clumping/receipts/parthenope_at_claim/receipt.json) | pantheon_plus_disjoint_sn ≥ 69.928 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| pmf_baryon_clumping | growth | [uncovered](analyses/pmf_baryon_clumping/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| pmf_baryon_clumping | growth_at_claim | [uncovered](analyses/pmf_baryon_clumping/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| pmf_baryon_clumping | dovekie | [uncovered](analyses/pmf_baryon_clumping/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| pmf_baryon_clumping | dovekie_at_claim | [contradicted](analyses/pmf_baryon_clumping/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, shares fit inputs |
| pmf_baryon_clumping | h0dn | [uncovered](analyses/pmf_baryon_clumping/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| pmf_baryon_clumping | h0dn_at_claim | [uncovered](analyses/pmf_baryon_clumping/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| pmf_baryon_clumping | same_host | [vacuous](analyses/pmf_baryon_clumping/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| pmf_baryon_clumping | same_host_at_claim | [vacuous](analyses/pmf_baryon_clumping/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| pmf_baryon_clumping | duality | [uncovered](analyses/pmf_baryon_clumping/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| pmf_baryon_clumping | duality_at_claim | [uncovered](analyses/pmf_baryon_clumping/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| pmf_phenomenological_clumping | primary_box | [uncovered](analyses/pmf_phenomenological_clumping/receipts/primary_box/receipt.json) | [54.344, 54.345] | bao, early | — | — | — | — |
| pmf_phenomenological_clumping | primary_witness | [uncovered](analyses/pmf_phenomenological_clumping/receipts/primary_witness/receipt.json) | [53.949, 53.950] | bao, early | — | — | — | — |
| pmf_phenomenological_clumping | growth | [uncovered](analyses/pmf_phenomenological_clumping/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| pmf_phenomenological_clumping | growth_at_claim | [uncovered](analyses/pmf_phenomenological_clumping/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| pmf_phenomenological_clumping | dovekie | [uncovered](analyses/pmf_phenomenological_clumping/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| pmf_phenomenological_clumping | dovekie_at_claim | [contradicted](analyses/pmf_phenomenological_clumping/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data |
| pmf_phenomenological_clumping | h0dn | [uncovered](analyses/pmf_phenomenological_clumping/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| pmf_phenomenological_clumping | h0dn_at_claim | [uncovered](analyses/pmf_phenomenological_clumping/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| pmf_phenomenological_clumping | same_host | [vacuous](analyses/pmf_phenomenological_clumping/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| pmf_phenomenological_clumping | same_host_at_claim | [vacuous](analyses/pmf_phenomenological_clumping/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| pmf_phenomenological_clumping | duality | [uncovered](analyses/pmf_phenomenological_clumping/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| pmf_phenomenological_clumping | duality_at_claim | [uncovered](analyses/pmf_phenomenological_clumping/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| quartic_early_modified_gravity | primary_box | [uncovered](analyses/quartic_early_modified_gravity/receipts/primary_box/receipt.json) | unavailable | age, bao, clocks, deuterium, early, helium, ladder, sn_shape | — | — | — | — |
| quartic_early_modified_gravity | primary_witness | [contradicted](analyses/quartic_early_modified_gravity/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 91.271 (given the other core budgets) | bao, deuterium, early, helium | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| quartic_early_modified_gravity | growth | [uncovered](analyses/quartic_early_modified_gravity/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| quartic_early_modified_gravity | growth_at_claim | [uncovered](analyses/quartic_early_modified_gravity/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| quartic_early_modified_gravity | dovekie | [uncovered](analyses/quartic_early_modified_gravity/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| quartic_early_modified_gravity | dovekie_at_claim | [contradicted](analyses/quartic_early_modified_gravity/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, shares fit inputs |
| quartic_early_modified_gravity | h0dn | [uncovered](analyses/quartic_early_modified_gravity/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| quartic_early_modified_gravity | h0dn_at_claim | [uncovered](analyses/quartic_early_modified_gravity/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| quartic_early_modified_gravity | same_host | [uncovered](analyses/quartic_early_modified_gravity/receipts/same_host/receipt.json) | blocked | paired_hosts | — | — | — | — |
| quartic_early_modified_gravity | same_host_at_claim | [uncovered](analyses/quartic_early_modified_gravity/receipts/same_host_at_claim/receipt.json) | blocked | paired_hosts | — | — | — | — |
| quartic_early_modified_gravity | duality | [uncovered](analyses/quartic_early_modified_gravity/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| quartic_early_modified_gravity | duality_at_claim | [uncovered](analyses/quartic_early_modified_gravity/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| quartic_early_modified_gravity | bbn | [uncovered](analyses/quartic_early_modified_gravity/receipts/bbn/receipt.json) | unavailable | deuterium, helium | — | — | — | — |
| quartic_early_modified_gravity | bbn_at_claim | [uncovered](analyses/quartic_early_modified_gravity/receipts/bbn_at_claim/receipt.json) | unavailable | deuterium, helium | — | — | — | — |
| self_interacting_dark_radiation | primary_box | [uncovered](analyses/self_interacting_dark_radiation/receipts/primary_box/receipt.json) | [57.423, 57.424] | bao, early | — | — | — | — |
| self_interacting_dark_radiation | primary_witness | [contradicted](analyses/self_interacting_dark_radiation/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 303.502 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| self_interacting_dark_radiation | growth | [uncovered](analyses/self_interacting_dark_radiation/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| self_interacting_dark_radiation | growth_at_claim | [uncovered](analyses/self_interacting_dark_radiation/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| self_interacting_dark_radiation | dovekie | [uncovered](analyses/self_interacting_dark_radiation/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| self_interacting_dark_radiation | dovekie_at_claim | [uncovered](analyses/self_interacting_dark_radiation/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| self_interacting_dark_radiation | h0dn | [uncovered](analyses/self_interacting_dark_radiation/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| self_interacting_dark_radiation | h0dn_at_claim | [uncovered](analyses/self_interacting_dark_radiation/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| self_interacting_dark_radiation | same_host | [not_contradicted](analyses/self_interacting_dark_radiation/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| self_interacting_dark_radiation | same_host_at_claim | [not_contradicted](analyses/self_interacting_dark_radiation/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| self_interacting_dark_radiation | duality | [uncovered](analyses/self_interacting_dark_radiation/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| self_interacting_dark_radiation | duality_at_claim | [uncovered](analyses/self_interacting_dark_radiation/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| self_interacting_dark_radiation | bbn | [vacuous](analyses/self_interacting_dark_radiation/receipts/bbn/receipt.json) | ≤ 6.634 | — | — | — | — | — |
| self_interacting_dark_radiation | bbn_at_claim | [vacuous](analyses/self_interacting_dark_radiation/receipts/bbn_at_claim/receipt.json) | ≤ 0.369 | — | — | — | — | — |
| sign_switching_vacuum | primary_box | [uncovered](analyses/sign_switching_vacuum/receipts/primary_box/receipt.json) | [5.317, 5.318] | bao, clocks, deuterium, early, helium, sn_shape | — | — | — | — |
| sign_switching_vacuum | primary_witness | [contradicted](analyses/sign_switching_vacuum/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 223.689 (given the other core budgets) | bao | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| sign_switching_vacuum | growth | [uncovered](analyses/sign_switching_vacuum/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| sign_switching_vacuum | growth_at_claim | [uncovered](analyses/sign_switching_vacuum/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| sign_switching_vacuum | dovekie | [uncovered](analyses/sign_switching_vacuum/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, dovekie_sn, shoes_mb | — | — | — | — |
| sign_switching_vacuum | dovekie_at_claim | [uncovered](analyses/sign_switching_vacuum/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| sign_switching_vacuum | h0dn | [uncovered](analyses/sign_switching_vacuum/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| sign_switching_vacuum | h0dn_at_claim | [uncovered](analyses/sign_switching_vacuum/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, h0dn_local | — | — | — | — |
| sign_switching_vacuum | same_host | [vacuous](analyses/sign_switching_vacuum/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| sign_switching_vacuum | same_host_at_claim | [vacuous](analyses/sign_switching_vacuum/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| sign_switching_vacuum | duality | [uncovered](analyses/sign_switching_vacuum/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| sign_switching_vacuum | duality_at_claim | [uncovered](analyses/sign_switching_vacuum/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| sn_host_mass_step | primary_box | [uncovered](analyses/sn_host_mass_step/receipts/primary_box/receipt.json) | [22.565, 22.566] | sn_shape | — | — | — | — |
| sn_host_mass_step | primary_witness | [contradicted](analyses/sn_host_mass_step/receipts/primary_witness/receipt.json) | planck_pr4_camspec_compressed ≥ 9.507 (given the other core budgets) | sn_shape | — | early, global_joint | pantheon_plus_calibrator_mb,planck_pr4_camspec_compressed, planck_pr4_camspec_compressed | control tension, shares fit inputs / control tension, outside fit |
| sn_host_mass_step | growth | [not_contradicted](analyses/sn_host_mass_step/receipts/growth/receipt.json) | ≤ 2.374 | — | — | — | — | — |
| sn_host_mass_step | growth_at_claim | [not_contradicted](analyses/sn_host_mass_step/receipts/growth_at_claim/receipt.json) | ≤ 0.229 | — | — | — | — | — |
| sn_host_mass_step | dovekie | [uncovered](analyses/sn_host_mass_step/receipts/dovekie/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| sn_host_mass_step | dovekie_at_claim | [contradicted](analyses/sn_host_mass_step/receipts/dovekie_at_claim/receipt.json) | unresolved | shoes_mb | — | bao_desi_dr2 | desi_dr2_bao | outside control, outside fit |
| sn_host_mass_step | h0dn | [contradicted](analyses/sn_host_mass_step/receipts/h0dn/receipt.json) | h0dn_v00_h0_mb ≥ 29.624 (given the other core budgets) | — | — | global_joint | h0dn_v00_h0_mb,planck_pr4_camspec_compressed | shares control data |
| sn_host_mass_step | h0dn_at_claim | [contradicted](analyses/sn_host_mass_step/receipts/h0dn_at_claim/receipt.json) | conflict | — | — | bao_desi_dr2, early_cmb, global_joint | desi_dr2_bao, planck_pr4_camspec_compressed | control tension, outside fit / outside control, outside fit |
| sn_host_mass_step | same_host | [not_contradicted](analyses/sn_host_mass_step/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| sn_host_mass_step | same_host_at_claim | [not_contradicted](analyses/sn_host_mass_step/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| sn_host_mass_step | duality | [not_contradicted](analyses/sn_host_mass_step/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| sn_host_mass_step | duality_at_claim | [not_contradicted](analyses/sn_host_mass_step/receipts/duality_at_claim/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| timescape | primary_box | [uncovered](analyses/timescape/receipts/primary_box/receipt.json) | [45.241, 45.242] | bao, clocks, deuterium, early, helium | — | — | — | — |
| timescape | primary_witness | [uncovered](analyses/timescape/receipts/primary_witness/receipt.json) | unresolved | bao, clocks, deuterium, early, helium | — | — | — | — |
| timescape | growth | [uncovered](analyses/timescape/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| timescape | growth_at_claim | [uncovered](analyses/timescape/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| timescape | dovekie | [uncovered](analyses/timescape/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| timescape | dovekie_at_claim | [contradicted](analyses/timescape/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, shares fit inputs |
| timescape | h0dn | [uncovered](analyses/timescape/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| timescape | h0dn_at_claim | [uncovered](analyses/timescape/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| timescape | same_host | [vacuous](analyses/timescape/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| timescape | same_host_at_claim | [vacuous](analyses/timescape/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| timescape | duality | [uncovered](analyses/timescape/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| timescape | duality_at_claim | [uncovered](analyses/timescape/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| wess_zumino_dark_radiation | primary_box | [uncovered](analyses/wess_zumino_dark_radiation/receipts/primary_box/receipt.json) | [54.323, 54.324] | bao, early | — | — | — | — |
| wess_zumino_dark_radiation | primary_witness | [uncovered](analyses/wess_zumino_dark_radiation/receipts/primary_witness/receipt.json) | [53.180, 53.181] | bao, early | — | — | — | — |
| wess_zumino_dark_radiation | growth | [uncovered](analyses/wess_zumino_dark_radiation/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| wess_zumino_dark_radiation | growth_at_claim | [uncovered](analyses/wess_zumino_dark_radiation/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| wess_zumino_dark_radiation | dovekie | [uncovered](analyses/wess_zumino_dark_radiation/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| wess_zumino_dark_radiation | dovekie_at_claim | [contradicted](analyses/wess_zumino_dark_radiation/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, shares fit inputs |
| wess_zumino_dark_radiation | h0dn | [uncovered](analyses/wess_zumino_dark_radiation/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| wess_zumino_dark_radiation | h0dn_at_claim | [uncovered](analyses/wess_zumino_dark_radiation/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| wess_zumino_dark_radiation | same_host | [vacuous](analyses/wess_zumino_dark_radiation/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| wess_zumino_dark_radiation | same_host_at_claim | [vacuous](analyses/wess_zumino_dark_radiation/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| wess_zumino_dark_radiation | duality | [uncovered](analyses/wess_zumino_dark_radiation/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| wess_zumino_dark_radiation | duality_at_claim | [uncovered](analyses/wess_zumino_dark_radiation/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |
| wess_zumino_dark_radiation | bbn | [vacuous](analyses/wess_zumino_dark_radiation/receipts/bbn/receipt.json) | ≤ 1.233 | — | — | — | — | — |
| wess_zumino_dark_radiation | bbn_at_claim | [vacuous](analyses/wess_zumino_dark_radiation/receipts/bbn_at_claim/receipt.json) | ≤ 1.093 | — | — | — | — | — |
