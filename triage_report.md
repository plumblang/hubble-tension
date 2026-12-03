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
| early_dark_energy | primary_box | [uncovered](analyses/early_dark_energy/receipts/primary_box/receipt.json) | unresolved | bao, early | — | — | — | — |
| early_dark_energy | primary_witness | [uncovered](analyses/early_dark_energy/receipts/primary_witness/receipt.json) | [48.230, 55.782] | bao, early | — | — | — | — |
| early_dark_energy | parthenope_at_claim | [uncovered](analyses/early_dark_energy/receipts/parthenope_at_claim/receipt.json) | [50.986, 58.538] | bao, early | — | — | — | — |
| early_dark_energy | shoes_at_claim | [uncovered](analyses/early_dark_energy/receipts/shoes_at_claim/receipt.json) | unresolved | bao, early | — | — | — | — |
| early_dark_energy | shoes_parthenope_at_claim | [contradicted](analyses/early_dark_energy/receipts/shoes_parthenope_at_claim/receipt.json) | conflict | bao, early | — | deuterium, global_joint | cooke_2018_dh | outside control, outside fit |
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
| extra_radiation | primary_box | [uncovered](analyses/extra_radiation/receipts/primary_box/receipt.json) | unassessed | bao, early | — | — | — | — |
| extra_radiation | primary_witness | [contradicted](analyses/extra_radiation/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 805.515 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| extra_radiation | positive_box | [uncovered](analyses/extra_radiation/receipts/positive_box/receipt.json) | unassessed | bao, early | — | — | — | — |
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
| late_w0wa | primary_box | [uncovered](analyses/late_w0wa/receipts/primary_box/receipt.json) | unassessed | bao, deuterium, early, helium | — | — | — | — |
| late_w0wa | primary_witness | [contradicted](analyses/late_w0wa/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 358.908 (given the other core budgets) | — | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| late_w0wa | historical_box | [uncovered](analyses/late_w0wa/receipts/historical_box/receipt.json) | unresolved | bao, deuterium, early, helium | — | — | — | — |
| late_w0wa | primary_dovekie_witness | [contradicted](analyses/late_w0wa/receipts/primary_dovekie_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 356.442 (given the other core budgets) | early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, shares fit inputs |
| late_w0wa | dovekie_witness | [uncovered](analyses/late_w0wa/receipts/dovekie_witness/receipt.json) | [31.556, 31.557] | shoes_mb | — | — | — | — |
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
| screened_fifth_force | primary_box | [unresolved](analyses/screened_fifth_force/receipts/primary_box/receipt.json) | unresolved | — | — | — | — | — |
| screened_fifth_force | primary_witness | [unresolved](analyses/screened_fifth_force/receipts/primary_witness/receipt.json) | [56.902, 58.392] | — | — | — | — | — |
| screened_fifth_force | growth | [uncovered](analyses/screened_fifth_force/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| screened_fifth_force | dovekie | [uncovered](analyses/screened_fifth_force/receipts/dovekie/receipt.json) | [37.517, 37.518] | shoes_mb | — | — | — | — |
| screened_fifth_force | h0dn | [uncovered](analyses/screened_fifth_force/receipts/h0dn/receipt.json) | ≤ 15.176 | h0dn_local | — | — | — | — |
| screened_fifth_force | same_host | [not_contradicted](analyses/screened_fifth_force/receipts/same_host/receipt.json) | ≤ 7.852 | — | — | — | — | — |
| screened_fifth_force | duality | [not_contradicted](analyses/screened_fifth_force/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — | — | — |
| varying_electron_mass | primary_box | [uncovered](analyses/varying_electron_mass/receipts/primary_box/receipt.json) | unassessed | bao, early | — | — | — | — |
| varying_electron_mass | primary_witness | [contradicted](analyses/varying_electron_mass/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 112.652 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| varying_electron_mass | parthenope_at_claim | [contradicted](analyses/varying_electron_mass/receipts/parthenope_at_claim/receipt.json) | pantheon_plus_disjoint_sn ≥ 112.652 (given the other core budgets) | bao, early | — | global_joint | pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn | control tension, outside fit |
| varying_electron_mass | growth | [uncovered](analyses/varying_electron_mass/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| varying_electron_mass | growth_at_claim | [uncovered](analyses/varying_electron_mass/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — | — | — |
| varying_electron_mass | dovekie | [uncovered](analyses/varying_electron_mass/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | — | — | — |
| varying_electron_mass | dovekie_at_claim | [contradicted](analyses/varying_electron_mass/receipts/dovekie_at_claim/receipt.json) | unavailable | bao_desi_dr2, shoes_mb | — | dovekie_sn | — | shares control data, outside fit |
| varying_electron_mass | h0dn | [uncovered](analyses/varying_electron_mass/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| varying_electron_mass | h0dn_at_claim | [uncovered](analyses/varying_electron_mass/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — | — | — |
| varying_electron_mass | same_host | [not_contradicted](analyses/varying_electron_mass/receipts/same_host/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| varying_electron_mass | same_host_at_claim | [vacuous](analyses/varying_electron_mass/receipts/same_host_at_claim/receipt.json) | ≤ 5.060 | — | — | — | — | — |
| varying_electron_mass | duality | [uncovered](analyses/varying_electron_mass/receipts/duality/receipt.json) | blocked | duality_tilt | — | — | — | — |
| varying_electron_mass | duality_at_claim | [uncovered](analyses/varying_electron_mass/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — | — | — |

## Ranked corpus analyses

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Joint excluded | Conflicting blocks | Conflict core | Conflict lineage |
|---|---|---|---|---|---|---|---|---|
| cepheid_crowding | primary_box | [uncovered](analyses/cepheid_crowding/receipts/primary_box/receipt.json) | [59.195, 60.288] | ladder | — | — | — | — |
| cepheid_crowding | primary_witness | [uncovered](analyses/cepheid_crowding/receipts/primary_witness/receipt.json) | [56.727, 58.225] | ladder | — | — | — | — |
| cepheid_crowding | fixed_pantheon_template | [not_contradicted](analyses/cepheid_crowding/receipts/fixed_pantheon_template/receipt.json) | [58.617, 60.114] | — | — | — | — | — |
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
| cold_nede | primary_box | [uncovered](analyses/cold_nede/receipts/primary_box/receipt.json) | unresolved | bao, early | — | — | — | — |
| cold_nede | primary_witness | [uncovered](analyses/cold_nede/receipts/primary_witness/receipt.json) | unresolved | bao, early | — | — | — | — |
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
| sign_switching_vacuum | primary_box | [uncovered](analyses/sign_switching_vacuum/receipts/primary_box/receipt.json) | unassessed | bao, clocks, deuterium, early, helium, sn_shape | — | — | — | — |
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
| sn_host_mass_step | primary_box | [uncovered](analyses/sn_host_mass_step/receipts/primary_box/receipt.json) | [22.553, 23.620] | sn_shape | — | — | — | — |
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
