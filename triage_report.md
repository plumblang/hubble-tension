# Hubble proposal audits

Companions reuse some primary observations. Read each column independently.

## Reference control

| Idea | Audit | Verdict | χ² of evaluated observations | Blocked blocks | Conflict core |
|---|---|---|---|---|---|
| baseline | primary_box | [unresolved](baseline/receipts/primary_box/receipt.json) | unresolved | — | — |
| baseline | primary_witness | [unresolved](baseline/receipts/primary_witness/receipt.json) | unresolved | — | — |
| baseline | growth | [vacuous](baseline/receipts/growth/receipt.json) | ≤ 2.374 | — | — |
| baseline | dovekie | [vacuous](baseline/receipts/dovekie/receipt.json) | ≤ 24.336 | dovekie_sn | — |
| baseline | h0dn | [vacuous](baseline/receipts/h0dn/receipt.json) | ≤ 20.866 | h0dn_local | — |
| baseline | same_host | [vacuous](baseline/receipts/same_host/receipt.json) | blocked | paired_hosts | — |
| baseline | duality | [vacuous](baseline/receipts/duality/receipt.json) | ≈ 3.738 | — | — |

## Proposals

| Idea | Audit | Verdict | χ² of evaluated observations | Blocked blocks | Conflict core |
|---|---|---|---|---|---|
| late_w0wa | primary_box | [vacuous](analyses/late_w0wa/receipts/primary_box/receipt.json) | unresolved | ladder | — |
| late_w0wa | primary_witness | [vacuous](analyses/late_w0wa/receipts/primary_witness/receipt.json) | unresolved | ladder | — |
| late_w0wa | growth | [vacuous](analyses/late_w0wa/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — |
| late_w0wa | dovekie | [vacuous](analyses/late_w0wa/receipts/dovekie/receipt.json) | ≤ 9.494 | dovekie_sn | — |
| late_w0wa | h0dn | [vacuous](analyses/late_w0wa/receipts/h0dn/receipt.json) | ≤ 32.068 | h0dn_local | — |
| late_w0wa | same_host | [vacuous](analyses/late_w0wa/receipts/same_host/receipt.json) | blocked | paired_hosts | — |
| late_w0wa | duality | [vacuous](analyses/late_w0wa/receipts/duality/receipt.json) | blocked | duality_tilt | — |
| screened_fifth_force | primary_box | [unresolved](analyses/screened_fifth_force/receipts/primary_box/receipt.json) | unresolved | — | — |
| screened_fifth_force | primary_witness | [not_contradicted](analyses/screened_fifth_force/receipts/primary_witness/receipt.json) | [62.336, 63.826] | — | — |
| screened_fifth_force | growth | [vacuous](analyses/screened_fifth_force/receipts/growth/receipt.json) | unavailable | growth_desi, shear_s8 | — |
| screened_fifth_force | dovekie | [vacuous](analyses/screened_fifth_force/receipts/dovekie/receipt.json) | ≤ 19.728 | dovekie_sn | — |
| screened_fifth_force | h0dn | [vacuous](analyses/screened_fifth_force/receipts/h0dn/receipt.json) | ≤ 20.866 | h0dn_local | — |
| screened_fifth_force | same_host | [vacuous](analyses/screened_fifth_force/receipts/same_host/receipt.json) | ≤ 7.852 | — | — |
| screened_fifth_force | duality | [vacuous](analyses/screened_fifth_force/receipts/duality/receipt.json) | ≈ 3.738 | — | — |
