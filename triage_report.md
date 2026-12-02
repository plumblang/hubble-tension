# Hubble proposal audits

Each scope can choose its own witness. Some companions reuse primary observations, so read their verdicts separately.

## Reference control

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Conflict core |
|---|---|---|---|---|---|
| baseline | primary_box | [contradicted](baseline/receipts/primary_box/receipt.json) | pantheon_disjoint_sn ≥ 99.111 (given the other core budgets) | — | early_cmb_gaussian,mb_projection,pantheon_disjoint_sn |
| baseline | primary_witness | [contradicted](baseline/receipts/primary_witness/receipt.json) | pantheon_disjoint_sn ≥ 99.111 (given the other core budgets) | — | early_cmb_gaussian,mb_projection,pantheon_disjoint_sn |
| baseline | growth | [not_contradicted](baseline/receipts/growth/receipt.json) | ≤ 2.374 | — | — |
| baseline | dovekie | [not_contradicted](baseline/receipts/dovekie/receipt.json) | [37.517, 37.518] | — | — |
| baseline | h0dn | [contradicted](baseline/receipts/h0dn/receipt.json) | h0dn_v00_h0_mb ≥ 32.948 (given the other core budgets) | — | early_cmb_gaussian,h0dn_v00_h0_mb |
| baseline | same_host | [not_contradicted](baseline/receipts/same_host/receipt.json) | ≈ 5.060 | — | — |
| baseline | duality | [not_contradicted](baseline/receipts/duality/receipt.json) | ≈ 3.738 | — | — |

## Proposals

| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Conflict core |
|---|---|---|---|---|---|
| late_w0wa | primary_box | [unresolved](analyses/late_w0wa/receipts/primary_box/receipt.json) | unresolved | — | — |
| late_w0wa | primary_witness | [unresolved](analyses/late_w0wa/receipts/primary_witness/receipt.json) | unresolved | — | — |
| late_w0wa | growth | [uncovered](analyses/late_w0wa/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — |
| late_w0wa | dovekie | [not_contradicted](analyses/late_w0wa/receipts/dovekie/receipt.json) | [45.077, 45.078] | — | — |
| late_w0wa | h0dn | [uncovered](analyses/late_w0wa/receipts/h0dn/receipt.json) | ≤ 30.449 | h0dn_local | — |
| late_w0wa | same_host | [not_contradicted](analyses/late_w0wa/receipts/same_host/receipt.json) | ≈ 5.060 | — | — |
| late_w0wa | duality | [uncovered](analyses/late_w0wa/receipts/duality/receipt.json) | blocked | duality_tilt | — |
| screened_fifth_force | primary_box | [accommodation](analyses/screened_fifth_force/receipts/primary_box/receipt.json) | [63.052, 63.991] | — | baseline: early_cmb_gaussian, mb_projection, pantheon_disjoint_sn |
| screened_fifth_force | primary_witness | [accommodation](analyses/screened_fifth_force/receipts/primary_witness/receipt.json) | [60.910, 62.400] | — | baseline: early_cmb_gaussian, mb_projection, pantheon_disjoint_sn |
| screened_fifth_force | growth | [uncovered](analyses/screened_fifth_force/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — |
| screened_fifth_force | dovekie | [not_contradicted](analyses/screened_fifth_force/receipts/dovekie/receipt.json) | [37.836, 37.837] | — | — |
| screened_fifth_force | h0dn | [uncovered](analyses/screened_fifth_force/receipts/h0dn/receipt.json) | ≤ 15.197 | h0dn_local | — |
| screened_fifth_force | same_host | [not_contradicted](analyses/screened_fifth_force/receipts/same_host/receipt.json) | ≤ 7.852 | — | — |
| screened_fifth_force | duality | [not_contradicted](analyses/screened_fifth_force/receipts/duality/receipt.json) | ≈ 3.738 | — | — |
