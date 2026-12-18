# Plumb Receipt: `test.plumb`

- Attempt: `attempt-9067622db9461713a58e2d599d820040588e1d40823c10ac4e9e82840f4656e1`
- Target: `test.plumb`
- IR SHA-256: `ea154f10115847915cd35239ef2a4a87197db3a8c97c333d25d3df87d0d17eb3`
- Inputs SHA-256: `850ea109ba4815c14cbac9297c2a12ca509d6cfa4f0f58c309d4e8fb6542eb6f`
- Body SHA-256: `ced26df8d80e950eb063f6886bea962e718ad0e5e51c439ca45bb787cad6e969`

## Open Goals

9 open: missing_prediction=2  broken_premise=2  missing_data=1  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `missing_prediction` | `missing_axis / bao.d_m_over_r_d` | `bao.d_m_over_r_d` | predict `bao.d_m_over_r_d` over (z) from `radial_law` |
| `missing_prediction` | `missing_axis / bao.d_v_over_r_d` | `bao.d_v_over_r_d` | predict `bao.d_v_over_r_d` over (z) from `radial_law` |
| `broken_premise` | `missing_transfer / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `missing_transfer / six_radial` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `six_radial` |
| `missing_data` | `same_rulers` |  | supply the empirical input for `same_rulers` (unknown_dataset_dependence) |
| `unproved_assumption` | `numeric.distance` | `numerical` | state a proposition on `numeric.distance` (`states ...`) and discharge it with certified_quadrature, ode_residual, ode_enclosure, interval_enclosure, or lean |
| `unproved_assumption` | `regime.point_shape` | `regime` | — |
| `unproved_assumption` | `regime.stellar_clock` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 37 |
| `blocked` | 3 |
| `compared` | 28 |
| `conditional_result` | 4 |
| `conflict` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 5 |
| `open_premises` | 4 |
| `tested_domain` | 8 |

Open premises: `numeric.distance`, `regime.point_shape`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - bounded_target                   CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  by interval_enclosure  [assumptions=0, ontology=0]
  - clock_geometry_clocks            COMPARED(chi2=[118106381864403522801/18446744073709551616, 59053190932201761401/9223372036854775808] (~[6.40256, 6.40256]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - clock_geometry_rulers            COMPARED(chi2=[47157907432647380217/9223372036854775808, 94315814865294760435/18446744073709551616] (~[5.112871, 5.112871]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - clock_radial_clocks              COMPARED(chi2=[122535310013031211755/18446744073709551616, 30633827503257802939/4611686018427387904] (~[6.642652, 6.642652]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - clock_radial_rulers              COMPARED(chi2=[70909390707755475213/18446744073709551616, 35454695353877737607/9223372036854775808] (~[3.844006, 3.844006]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - clocks_clocks                    COMPARED(chi2=[56381176765308318491/9223372036854775808, 112762353530616636983/18446744073709551616] (~[6.112859, 6.112859]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - clocks_rulers                    COMPARED(chi2=[229782422922860788527/18446744073709551616, 14361401432678799283/1152921504606846976] (~[12.45653, 12.45653]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - common_gain                      CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  by exact_symbolic  [assumptions=0, ontology=0]
  - constant_clocks                  CONFLICT(DeclaredBudgetExceeded): chi2 = 18324580291561763037091502230266232265302137095159111367203749067979907219437851513662097822384687305758281593259625546369072562245139077903519031937106856762898368381956491372112841/417907048133847243324417096665609675432400046532864978201734421802021248427832336643902706127902470120931662169485481453660461759616724807258807543676807219200000000000000000000000 lies outside the declared acceptance budget  by gaussian_ldlt  [assumptions=10, ontology=0]
  - constant_rulers                  CONFLICT(DeclaredBudgetExceeded): chi2 = 10803358535773837096259830199440038207328767759115071386409451328089155077/3578673654123429568802129941067368829668692704520000000000000000000000 lies outside the declared acceptance budget  by gaussian_ldlt  [assumptions=11, ontology=1]
  - flat_clocks                      COMPARED(chi2=[122535310013031211755/18446744073709551616, 30633827503257802939/4611686018427387904] (~[6.642652, 6.642652]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - flat_null                        CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  by exact_symbolic  [assumptions=0, ontology=0]
  - flat_rulers                      COMPARED(chi2=[70909390707755475213/18446744073709551616, 35454695353877737607/9223372036854775808] (~[3.844006, 3.844006]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - geometry_clocks                  COMPARED(chi2=[118255541719611940495/18446744073709551616, 7390971357475746281/1152921504606846976] (~[6.410646, 6.410646]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - geometry_rulers                  COMPARED(chi2=[94543325818849456793/18446744073709551616, 47271662909424728397/9223372036854775808] (~[5.125204, 5.125204]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - missing_axis                     BLOCKED(MissingBridge): no prediction maps theory `radial_law` onto role `bao.d_v_over_r_d`, and no chain of at most 6 rules reaches it  by gaussian_ldlt  [assumptions=4, ontology=1]
  - missing_transfer                 BLOCKED(IncompatibleConditioning): `six_radial` is conditioned on `radial_reduction` requiring `regime.template_near_fiducial`, which the model does not grant  by gaussian_ldlt  [assumptions=7, ontology=1]
  - positive_shape                   CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  by exact_symbolic  [assumptions=0, ontology=0]
  - primary_clocks                   COMPARED(chi2=[58910826004817838457/9223372036854775808, 117821652009635676915/18446744073709551616] (~[6.387125, 6.387125]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - primary_lcdm_clocks              COMPARED(chi2=[114903886807911679795/18446744073709551616, 28725971701977919949/4611686018427387904] (~[6.228952, 6.228952]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - primary_lcdm_rulers              COMPARED(chi2=[123051313371172123863/18446744073709551616, 15381414171396515483/2305843009213693952] (~[6.670625, 6.670625]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - primary_rulers                   COMPARED(chi2=[92325087194097433781/18446744073709551616, 46162543597048716891/9223372036854775808] (~[5.004953, 5.004953]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - primary_step_clocks              COMPARED(chi2=[58402199736473359999/9223372036854775808, 116804399472946719999/18446744073709551616] (~[6.331979, 6.331979]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - primary_step_lcdm_clocks         COMPARED(chi2=[116213443843524993757/18446744073709551616, 58106721921762496879/9223372036854775808] (~[6.299943, 6.299943]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - primary_step_lcdm_rulers         COMPARED(chi2=[103524398633065016473/18446744073709551616, 51762199316532508237/9223372036854775808] (~[5.612069, 5.612069]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - primary_step_rulers              COMPARED(chi2=[23893390450708306703/4611686018427387904, 95573561802833226813/18446744073709551616] (~[5.181053, 5.181053]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - radial_clocks                    COMPARED(chi2=[61882925905486257729/9223372036854775808, 123765851810972515459/18446744073709551616] (~[6.70936, 6.70936]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - radial_rulers                    COMPARED(chi2=[70309933751288993299/18446744073709551616, 17577483437822248325/4611686018427387904] (~[3.811509, 3.811509]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - same_rulers                      BLOCKED(UnknownDatasetDependence): `six_radial` and `desi_dr2_bao` both read `desi_dr2_values["value"]`, so the joint comparison would count it twice  by gaussian_ldlt  [assumptions=7, ontology=1]
  - sn_clocks                        COMPARED(chi2=[30984508697320350211/4611686018427387904, 123938034789281400845/18446744073709551616] (~[6.718694, 6.718694]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - sn_lcdm_clocks                   COMPARED(chi2=[56435367264526689785/9223372036854775808, 112870734529053379571/18446744073709551616] (~[6.118735, 6.118735]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - sn_lcdm_rulers                   COMPARED(chi2=[201348644369010680617/18446744073709551616, 100674322184505340309/9223372036854775808] (~[10.915132, 10.915132]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - sn_rulers                        COMPARED(chi2=[126930369808412598263/18446744073709551616, 15866296226051574783/2305843009213693952] (~[6.880909, 6.880909]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - sn_step_clocks                   COMPARED(chi2=[115838153238039259641/18446744073709551616, 57919076619019629821/9223372036854775808] (~[6.279599, 6.279599]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - sn_step_lcdm_clocks              COMPARED(chi2=[115838153238039259641/18446744073709551616, 57919076619019629821/9223372036854775808] (~[6.279599, 6.279599]))  by gaussian_ldlt  [assumptions=6, ontology=0]
  - sn_step_lcdm_rulers              COMPARED(chi2=[27065629019001073071/4611686018427387904, 108262516076004292285/18446744073709551616] (~[5.868923, 5.868923]))  by gaussian_ldlt  [assumptions=7, ontology=1]
  - sn_step_rulers                   COMPARED(chi2=[27065629019001073071/4611686018427387904, 108262516076004292285/18446744073709551616] (~[5.868923, 5.868923]))  by gaussian_ldlt  [assumptions=7, ontology=1]
