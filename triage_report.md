# Hubble proposal audits

Each scope can choose its own witness. Some companions reuse primary observations, so read their verdicts separately.

## Reference control

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Conflicting blocks | Conflict core |
|---|---|---|---|---|---|---|
| baseline | primary_box | [contradicted](baseline/receipts/primary_box/receipt.json) | pantheon_plus_disjoint_sn ≥ 99.111 (given the other core budgets) | — | global_joint | pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed,shoes_2022_mb_marginal |
| baseline | primary_witness | [contradicted](baseline/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 99.111 (given the other core budgets) | — | global_joint | pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed,shoes_2022_mb_marginal |
| baseline | growth | [not_contradicted](baseline/receipts/growth/receipt.json) | ≤ 2.374 | — | — | — |
| baseline | dovekie | [uncovered](baseline/receipts/dovekie/receipt.json) | [37.517, 37.518] | — | — | — |
| baseline | h0dn | [contradicted](baseline/receipts/h0dn/receipt.json) | h0dn_v00_h0_mb ≥ 32.948 (given the other core budgets) | — | global_joint | h0dn_v00_h0_mb,planck_pr4_camspec_compressed |
| baseline | same_host | [not_contradicted](baseline/receipts/same_host/receipt.json) | ≈ 5.060 | — | — | — |
| baseline | duality | [not_contradicted](baseline/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — |

## Proposals

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Conflicting blocks | Conflict core |
|---|---|---|---|---|---|---|
| early_dark_energy | primary_box | [uncovered](analyses/early_dark_energy/receipts/primary_box/receipt.json) | [54.719, 58.040] | bao, early | — | — |
| early_dark_energy | primary_witness | [uncovered](analyses/early_dark_energy/receipts/primary_witness/receipt.json) | [48.862, 56.414] | bao, early | — | — |
| early_dark_energy | parthenope_at_claim | [uncovered](analyses/early_dark_energy/receipts/parthenope_at_claim/receipt.json) | [51.618, 59.170] | bao, early | — | — |
| early_dark_energy | shoes_at_claim | [uncovered](analyses/early_dark_energy/receipts/shoes_at_claim/receipt.json) | unresolved | bao, early | — | — |
| early_dark_energy | shoes_parthenope_at_claim | [contradicted](analyses/early_dark_energy/receipts/shoes_parthenope_at_claim/receipt.json) | conflict | bao, early | deuterium, global_joint | cooke_2018_dh |
| early_dark_energy | growth | [uncovered](analyses/early_dark_energy/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — |
| early_dark_energy | growth_at_claim | [uncovered](analyses/early_dark_energy/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — |
| early_dark_energy | dovekie | [uncovered](analyses/early_dark_energy/receipts/dovekie/receipt.json) | blocked | bao_desi_dr2, global_joint | — | — |
| early_dark_energy | dovekie_at_claim | [uncovered](analyses/early_dark_energy/receipts/dovekie_at_claim/receipt.json) | blocked | bao_desi_dr2, global_joint | — | — |
| early_dark_energy | h0dn | [uncovered](analyses/early_dark_energy/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| early_dark_energy | h0dn_at_claim | [uncovered](analyses/early_dark_energy/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| early_dark_energy | same_host | [vacuous](analyses/early_dark_energy/receipts/same_host/receipt.json) | ≈ 5.060 | — | — | — |
| early_dark_energy | same_host_at_claim | [vacuous](analyses/early_dark_energy/receipts/same_host_at_claim/receipt.json) | ≈ 5.060 | — | — | — |
| early_dark_energy | duality | [uncovered](analyses/early_dark_energy/receipts/duality/receipt.json) | blocked | duality_tilt | — | — |
| early_dark_energy | duality_at_claim | [uncovered](analyses/early_dark_energy/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — |
| extra_radiation | primary_box | [uncovered](analyses/extra_radiation/receipts/primary_box/receipt.json) | unassessed | bao, early | — | — |
| extra_radiation | primary_witness | [contradicted](analyses/extra_radiation/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 800.135 (given the other core budgets) | bao, early | global_joint | pantheon_plus_disjoint_sn,shoes_2022_mb_marginal |
| extra_radiation | positive_box | [uncovered](analyses/extra_radiation/receipts/positive_box/receipt.json) | unassessed | bao, early | — | — |
| extra_radiation | growth | [uncovered](analyses/extra_radiation/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — |
| extra_radiation | growth_at_claim | [uncovered](analyses/extra_radiation/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — |
| extra_radiation | dovekie | [uncovered](analyses/extra_radiation/receipts/dovekie/receipt.json) | blocked | bao_desi_dr2, global_joint | — | — |
| extra_radiation | dovekie_at_claim | [uncovered](analyses/extra_radiation/receipts/dovekie_at_claim/receipt.json) | blocked | bao_desi_dr2, global_joint | — | — |
| extra_radiation | h0dn | [uncovered](analyses/extra_radiation/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| extra_radiation | h0dn_at_claim | [uncovered](analyses/extra_radiation/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| extra_radiation | same_host | [not_contradicted](analyses/extra_radiation/receipts/same_host/receipt.json) | ≈ 5.060 | — | — | — |
| extra_radiation | same_host_at_claim | [not_contradicted](analyses/extra_radiation/receipts/same_host_at_claim/receipt.json) | ≈ 5.060 | — | — | — |
| extra_radiation | duality | [uncovered](analyses/extra_radiation/receipts/duality/receipt.json) | blocked | duality_tilt | — | — |
| extra_radiation | duality_at_claim | [uncovered](analyses/extra_radiation/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — |
| late_w0wa | primary_box | [uncovered](analyses/late_w0wa/receipts/primary_box/receipt.json) | ≤ 21.760 | bao, deuterium, early, helium | — | — |
| late_w0wa | primary_witness | [contradicted](analyses/late_w0wa/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 355.377 (given the other core budgets) | — | global_joint | pantheon_plus_disjoint_sn,shoes_2022_mb_marginal |
| late_w0wa | historical_box | [uncovered](analyses/late_w0wa/receipts/historical_box/receipt.json) | [44.756, 48.737] | bao, deuterium, early, helium | — | — |
| late_w0wa | primary_dovekie_witness | [contradicted](analyses/late_w0wa/receipts/primary_dovekie_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 352.927 (given the other core budgets) | early | global_joint | pantheon_plus_disjoint_sn,shoes_2022_mb_marginal |
| late_w0wa | dovekie_witness | [uncovered](analyses/late_w0wa/receipts/dovekie_witness/receipt.json) | [31.556, 31.557] | — | — | — |
| late_w0wa | growth | [uncovered](analyses/late_w0wa/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — |
| late_w0wa | growth_at_claim | [uncovered](analyses/late_w0wa/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — |
| late_w0wa | dovekie | [uncovered](analyses/late_w0wa/receipts/dovekie/receipt.json) | unavailable | bao_desi_dr2 | — | — |
| late_w0wa | dovekie_at_claim | [uncovered](analyses/late_w0wa/receipts/dovekie_at_claim/receipt.json) | [30.970, 30.971] | — | — | — |
| late_w0wa | h0dn | [uncovered](analyses/late_w0wa/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| late_w0wa | h0dn_at_claim | [uncovered](analyses/late_w0wa/receipts/h0dn_at_claim/receipt.json) | ≤ 10.761 | h0dn_local | — | — |
| late_w0wa | same_host | [vacuous](analyses/late_w0wa/receipts/same_host/receipt.json) | ≈ 5.060 | — | — | — |
| late_w0wa | same_host_at_claim | [vacuous](analyses/late_w0wa/receipts/same_host_at_claim/receipt.json) | ≈ 5.060 | — | — | — |
| late_w0wa | duality | [uncovered](analyses/late_w0wa/receipts/duality/receipt.json) | blocked | duality_tilt | — | — |
| late_w0wa | duality_at_claim | [uncovered](analyses/late_w0wa/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — |
| screened_fifth_force | primary_box | [accommodation](analyses/screened_fifth_force/receipts/primary_box/receipt.json) | [61.173, 62.263] | — | — | baseline: pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed, shoes_2022_mb_marginal |
| screened_fifth_force | primary_witness | [accommodation](analyses/screened_fifth_force/receipts/primary_witness/receipt.json) | [56.943, 58.433] | — | — | baseline: pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed, shoes_2022_mb_marginal |
| screened_fifth_force | growth | [uncovered](analyses/screened_fifth_force/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — |
| screened_fifth_force | dovekie | [uncovered](analyses/screened_fifth_force/receipts/dovekie/receipt.json) | [37.517, 37.518] | — | — | — |
| screened_fifth_force | h0dn | [uncovered](analyses/screened_fifth_force/receipts/h0dn/receipt.json) | ≤ 15.197 | h0dn_local | — | — |
| screened_fifth_force | same_host | [not_contradicted](analyses/screened_fifth_force/receipts/same_host/receipt.json) | ≤ 7.852 | — | — | — |
| screened_fifth_force | duality | [not_contradicted](analyses/screened_fifth_force/receipts/duality/receipt.json) | ≈ 3.738 | — | — | — |
| varying_electron_mass | primary_box | [uncovered](analyses/varying_electron_mass/receipts/primary_box/receipt.json) | unassessed | bao, early | — | — |
| varying_electron_mass | primary_witness | [contradicted](analyses/varying_electron_mass/receipts/primary_witness/receipt.json) | pantheon_plus_disjoint_sn ≥ 110.853 (given the other core budgets) | bao, early | global_joint | pantheon_plus_disjoint_sn,shoes_2022_mb_marginal |
| varying_electron_mass | parthenope_at_claim | [contradicted](analyses/varying_electron_mass/receipts/parthenope_at_claim/receipt.json) | pantheon_plus_disjoint_sn ≥ 110.853 (given the other core budgets) | bao, early | global_joint | pantheon_plus_disjoint_sn,shoes_2022_mb_marginal |
| varying_electron_mass | growth | [uncovered](analyses/varying_electron_mass/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — | — |
| varying_electron_mass | growth_at_claim | [uncovered](analyses/varying_electron_mass/receipts/growth_at_claim/receipt.json) | unavailable | growth_desi, shear_s8 | — | — |
| varying_electron_mass | dovekie | [uncovered](analyses/varying_electron_mass/receipts/dovekie/receipt.json) | blocked | bao_desi_dr2, global_joint | — | — |
| varying_electron_mass | dovekie_at_claim | [contradicted](analyses/varying_electron_mass/receipts/dovekie_at_claim/receipt.json) | blocked | bao_desi_dr2, global_joint | dovekie_sn | — |
| varying_electron_mass | h0dn | [uncovered](analyses/varying_electron_mass/receipts/h0dn/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| varying_electron_mass | h0dn_at_claim | [uncovered](analyses/varying_electron_mass/receipts/h0dn_at_claim/receipt.json) | unavailable | bao_desi_dr2, early_cmb, h0dn_local | — | — |
| varying_electron_mass | same_host | [not_contradicted](analyses/varying_electron_mass/receipts/same_host/receipt.json) | ≈ 5.060 | — | — | — |
| varying_electron_mass | same_host_at_claim | [vacuous](analyses/varying_electron_mass/receipts/same_host_at_claim/receipt.json) | ≈ 5.060 | — | — | — |
| varying_electron_mass | duality | [uncovered](analyses/varying_electron_mass/receipts/duality/receipt.json) | blocked | duality_tilt | — | — |
| varying_electron_mass | duality_at_claim | [uncovered](analyses/varying_electron_mass/receipts/duality_at_claim/receipt.json) | blocked | duality_tilt | — | — |
