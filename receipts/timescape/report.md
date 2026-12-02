# Plumb Receipt: `ladder/timescape.plumb`

- Attempt: `attempt-9a93a9ac7b29cb247cf1a114ce021c5749f7cc9983e870e9fd8206731ffed6b6`
- Target: `ladder/timescape.plumb`
- IR SHA-256: `dfa767f0ad9dab69b7cb643d3f0b4e1addfa788ffdd4a8336b71b6100e50d3bd`
- Inputs SHA-256: `fdcf9b697292cfb18796d7349a1eba6f9215f1c2b768dfc9b29f6fbf912659e0`
- Body SHA-256: `682b3566bb069c71b9691fa8c1a6e05ad8544a1532f1fa47d7c44d6c766e5457`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 49 |
| `blocked` | 1 |
| `compared` | 1 |
| `conditional_result` | 43 |
| `conflict` | 3 |
| `unassessed` | 1 |

## Findings

  - angular_shape_lower              CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - angular_shape_upper              CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - b_recovers_today_fraction        CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - dr2_without_transfer             BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - dressed_rate_today               CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - duley_volume_lower               CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - duley_volume_upper               CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - duley_wall_lower                 CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - duley_wall_upper                 CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - dust_n                           CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - dust_time                        CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - eq41_angular_shape_lower         CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - eq41_angular_shape_upper         CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - forward_redshift_satisfies_polynomial CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - high_rate_floor_part_1           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - high_rate_floor_part_2           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - high_rate_floor_part_3           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - high_rate_floor_part_4           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - high_rate_stellar_floor_conflict CONFLICT(CertifiedEnclosure): [419716080000000000, 419716080000000000] Lt [1407100343721332253896445509739836934233359/3626777458843887524118528, 1407100343721332253896447453773312589746283/3626777458843887524118528]  [assumptions=1, ontology=0]
  - high_rate_wall_lower             CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - high_rate_wall_upper             CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - lapse_today                      CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - low_rate_exceeds_selection_floor CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - q_after_transition               CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - q_before_transition              CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - reciprocity_at_emission          CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - root_bracket_z0510_hi            CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - root_bracket_z0510_lo            CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - root_bracket_z2330_hi            CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - root_bracket_z2330_lo            CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - sn_shape_volume_lower            CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - sn_shape_volume_upper            CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - sn_shape_wall_lower              CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - sn_shape_wall_upper              CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - stellar_population               UNASSESSED(NoCatalogueEntry): Stellar ages, formation delays and stellar-model systematics  [assumptions=0, ontology=0]
  - today_fraction                   CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - today_fraction_identity          CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=0, ontology=0]
  - today_root                       CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - tracker_age_pass                 COMPARED(chi2=[26352308906284067/18446744073709551616, 6588077226571017/4611686018427387904] (~[0.001429, 0.001429]))  [assumptions=3, ontology=1]
  - tracker_dh_rd_z0510_hi           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - tracker_dh_rd_z0510_lo           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - tracker_dh_rd_z2330_hi           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - tracker_dh_rd_z2330_lo           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - tracker_dm_rd_z0510_hi           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - tracker_dm_rd_z0510_lo           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - tracker_dm_rd_z2330_hi           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - tracker_dm_rd_z2330_lo           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - tracker_high_rate_age_box        CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [fixture_wall_age]; joint chi2 >= 3513392122224015884211854448963151709125/42535295865117307932921825928971026432  [assumptions=5, ontology=1]
  - tracker_high_rate_age_conflict   CONFLICT(DeclaredBudgetExceeded): chi2 = [2346722753478685417917/4611686018427387904, 9386891013914741671669/18446744073709551616] lies outside the declared acceptance budget  [assumptions=5, ontology=1]
