# Plumb Receipt: `ladder/timescape.plumb`

- Attempt: `attempt-a02bf873ceb719a57233b1a3622595b1deb5111801ca0092d0cbde31e05cb2ee`
- Target: `ladder/timescape.plumb`
- IR SHA-256: `92ab7c08d87878678bde4729d5a00ffeadfd811690171293593d30ec56d23df1`
- Inputs SHA-256: `7be653ddec8332bcf569096f7da138b942039b053795a9931c700a0298ee0f27`
- Body SHA-256: `b4f92a2631450d1ec4bb919e61361aa1dd94536880864ce8db79b5df4a8938ce`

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
  - dr2_without_transfer             BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=5, ontology=2]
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
