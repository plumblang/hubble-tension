# Plumb Hubble Triage Report (`hubble.backbone_t1`)

- **Papers directory:** `papers`
- **Locked scope:** `hubble.backbone_t1`
- **Candidates audited:** 4

## Summary

| Paper | Theory | Compile | Verdict | Next Action | Price (free / lit / drop) | Joint chi2 | Conflict Cores (MUS) | Uncovered Probes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `baseline_lcdm` | `baseline_lcdm` | `ok` | **`contradicted`** | `retire` | 0 (0/0/0) | unresolved | `early_cmb_gaussian,r22_projection (proved)` | none |
| `early_rd_shift` | `paper_early_rd_shift` | `ok` | **`uncovered`** | `escalate_tier` | 5 (1/1/3) | compared: [52.40, 59.05] | - | `bbn_deuterium` (calibration.primordial_deuterium_fit), `cmb_ladder` (regime.early_cmb_compression) |
| `late_w0wa` | `late_w0wa` | `ok` | **`uncovered`** | `escalate_tier` | 6 (2/3/1) | compared: [50.41, 52.97] | - | `cmb_ladder` (regime.r22_kinematic_q0j0) |
| `screened_fifth_force` | `screened_fifth_force` | `ok` | **`not_contradicted`** | `hold_for_promotion` | 7 (1/6/0) | compared: [62.84, 64.32] | - | none |

## Per-Paper Details

### `baseline_lcdm` (`papers/baseline_lcdm.plumb`)

- **Theory:** `baseline_lcdm`
- **Witness:** `none (full-box search)`
- **Compile:** `ok` | **Verdict:** `contradicted` | **Next action:** `retire`
- **Complexity:** price=0, free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0
- **Receipt:** `papers/triage/receipts/baseline_lcdm/receipt.json` (`ir_sha256=c999854588338abbc4f2cf1f904a6b897110321df561371f14f2d8e6a2b0260c`)
- **Global joint:** `unresolved` over 9 blocks (`cmb_ladder, bbn_deuterium, bbn_helium, bao_desi_dr2, sn_shape, chronometers, cosmic_age, growth_desi, shear_s8`); `joint.excluded`: none

| Block | Status | chi2_lo | chi2_hi | Detail |
| --- | --- | ---: | ---: | --- |
| `bao_desi_dr2` | `compared` | 0.00 | 24.34 |  |
| `bbn_deuterium` | `compared` | 0.00 | 0.43 |  |
| `bbn_helium` | `compared` | 0.28 | 0.28 |  |
| `chronometers` | `compared` | 0.00 | 6.43 |  |
| `cmb_ladder` | `conflict` | 0.00 | 510.04 |  |
| `cosmic_age` | `compared` | 0.00 | 0.02 |  |
| `growth_desi` | `compared` | 0.00 | 0.33 |  |
| `shear_s8` | `compared` | 0.00 | 1.84 |  |
| `sn_shape` | `compared` | 29.94 | 29.94 |  |

### `early_rd_shift` (`papers/early_rd_shift.plumb`)

- **Theory:** `paper_early_rd_shift`
- **Witness:** `papers/early_rd_shift.witness.json`
- **Compile:** `ok` | **Verdict:** `uncovered` | **Next action:** `escalate_tier`
- **Complexity:** price=5, free_parameters=1, numeric_literals=1, dropped_assumptions=3, candidate_assumptions=8
- **Receipt:** `papers/triage/receipts/early_rd_shift/receipt.json` (`ir_sha256=855d834ed272ab2cdc836fd935c3ece146781505dfb3798a85ee4f37dbd303c6`)
- **Global joint:** `compared` over 7 blocks (`bbn_helium, bao_desi_dr2, sn_shape, chronometers, cosmic_age, growth_desi, shear_s8`); `joint.excluded`: none

| Block | Status | chi2_lo | chi2_hi | Detail |
| --- | --- | ---: | ---: | --- |
| `bao_desi_dr2` | `compared` | 0.00 | 10.30 |  |
| `bbn_deuterium` | `blocked` | - | - | calibration.primordial_deuterium_fit |
| `bbn_helium` | `compared` | 0.28 | 0.28 |  |
| `chronometers` | `compared` | 0.00 | 6.48 |  |
| `cmb_ladder` | `blocked` | - | - | regime.early_cmb_compression |
| `cosmic_age` | `compared` | 0.00 | 1.22 |  |
| `growth_desi` | `compared` | 0.00 | 0.35 |  |
| `shear_s8` | `compared` | 0.00 | 0.28 |  |
| `sn_shape` | `compared` | 33.81 | 33.81 |  |

### `late_w0wa` (`papers/late_w0wa.plumb`)

- **Theory:** `late_w0wa`
- **Witness:** `papers/late_w0wa.witness.json`
- **Compile:** `ok` | **Verdict:** `uncovered` | **Next action:** `escalate_tier`
- **Complexity:** price=6, free_parameters=2, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=15
- **Receipt:** `papers/triage/receipts/late_w0wa/receipt.json` (`ir_sha256=6c4976083ae45c24ed9279aa3f4c23c5f64351e2038d75d89841bf0cf7da4cbd`)
- **Global joint:** `compared` over 8 blocks (`bbn_deuterium, bbn_helium, bao_desi_dr2, sn_shape, chronometers, cosmic_age, growth_desi, shear_s8`); `joint.excluded`: none

| Block | Status | chi2_lo | chi2_hi | Detail |
| --- | --- | ---: | ---: | --- |
| `bao_desi_dr2` | `compared` | 0.00 | 10.96 |  |
| `bbn_deuterium` | `compared` | 0.00 | 0.43 |  |
| `bbn_helium` | `compared` | 0.28 | 0.28 |  |
| `chronometers` | `compared` | 0.00 | 6.43 |  |
| `cmb_ladder` | `blocked` | - | - | regime.r22_kinematic_q0j0 |
| `cosmic_age` | `compared` | 0.00 | 0.05 |  |
| `growth_desi` | `compared` | 0.00 | 0.43 |  |
| `shear_s8` | `compared` | 0.00 | 1.55 |  |
| `sn_shape` | `compared` | 28.87 | 28.87 |  |

### `screened_fifth_force` (`papers/screened_fifth_force.plumb`)

- **Theory:** `screened_fifth_force`
- **Witness:** `papers/screened_fifth_force.witness.json`
- **Compile:** `ok` | **Verdict:** `not_contradicted` | **Next action:** `hold_for_promotion`
- **Complexity:** price=7, free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=3
- **Receipt:** `papers/triage/receipts/screened_fifth_force/receipt.json` (`ir_sha256=22bc20922eb76b39de7b15a7a7e473b9a264a71e9d6812ddcfcc81fb51c76117`)
- **Global joint:** `compared` over 9 blocks (`cmb_ladder, bbn_deuterium, bbn_helium, bao_desi_dr2, sn_shape, chronometers, cosmic_age, growth_desi, shear_s8`); `joint.excluded`: none

| Block | Status | chi2_lo | chi2_hi | Detail |
| --- | --- | ---: | ---: | --- |
| `bao_desi_dr2` | `compared` | 0.00 | 11.53 |  |
| `bbn_deuterium` | `compared` | 0.00 | 0.43 |  |
| `bbn_helium` | `compared` | 0.28 | 0.28 |  |
| `chronometers` | `compared` | 0.00 | 6.28 |  |
| `cmb_ladder` | `compared` | 0.00 | 5.15 |  |
| `cosmic_age` | `compared` | 0.00 | 0.09 |  |
| `growth_desi` | `compared` | 0.00 | 0.47 |  |
| `shear_s8` | `compared` | 0.00 | 0.03 |  |
| `sn_shape` | `compared` | 33.92 | 33.92 |  |
