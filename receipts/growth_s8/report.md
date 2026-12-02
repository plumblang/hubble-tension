# Plumb Receipt: `ladder/growth_s8.plumb`

- Attempt: `attempt-78964ed3d58d30686d048946a5ee2998cdd4df79680fea3ae421cb33627cee16`
- Target: `ladder/growth_s8.plumb`
- IR SHA-256: `bfc4b43c6c505a536c9f12056052dcc3df539592b13cc96ae8f333eb9a53c004`
- Inputs SHA-256: `8f4c367784b43eca7ab1cd3ad19e1b29653796a8f644af9e61ef233d1a2cf45e`
- Body SHA-256: `56b11972ee99248b6644c751173fd62f0efd84938c4d831134a5b0c379d854b8`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 20 |
| `blocked` | 5 |
| `compared` | 10 |
| `conditional_result` | 2 |
| `conflict` | 2 |
| `unassessed` | 1 |

## Findings

  - growth_dr1_overlaps_dr2          BLOCKED(UnknownDatasetDependence): `desi_lrg2_shape` and `desi_dr2_overlap_tagged` both read the shared lineage origin `desi_dr1_dr2_shared_tracers_sample`, so the joint comparison would count it twice  [assumptions=8, ontology=1]
  - growth_index_domain              BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=3, ontology=0]
  - growth_low_amplitude             CONFLICT(DeclaredBudgetExceeded): chi2 = [217302075939158412915/9223372036854775808, 434604151878410561805/18446744073709551616] lies outside the declared acceptance budget  [assumptions=6, ontology=0]
  - growth_reference_bgs             COMPARED(chi2=[17674352123081538699/18446744073709551616, 552323503846956077/576460752303423488] (~[0.958129, 0.958129]))  [assumptions=3, ontology=0]
  - growth_reference_elg2            COMPARED(chi2=[1431801142000202723/4611686018427387904, 5727204568003554659/18446744073709551616] (~[0.310472, 0.310472]))  [assumptions=3, ontology=0]
  - growth_reference_lrg1            COMPARED(chi2=[7671507316715040693/18446744073709551616, 7671507316718978845/18446744073709551616] (~[0.415873, 0.415873]))  [assumptions=3, ontology=0]
  - growth_reference_lrg2            COMPARED(chi2=[1647111526677610507/9223372036854775808, 3294223053371848765/18446744073709551616] (~[0.17858, 0.17858]))  [assumptions=3, ontology=0]
  - growth_reference_lrg3            COMPARED(chi2=[1547603655385021317/9223372036854775808, 1547603655414189147/9223372036854775808] (~[0.167792, 0.167792]))  [assumptions=3, ontology=0]
  - growth_reference_qso             COMPARED(chi2=[7427762145550369831/4611686018427387904, 3713881072776163015/2305843009213693952] (~[1.610639, 1.610639]))  [assumptions=3, ontology=0]
  - index_low_normalisation          CONFLICT(DeclaredBudgetExceeded): chi2 = [450123801185998677385/18446744073709551616, 14066368787066079063/576460752303423488] lies outside the declared acceptance budget  [assumptions=6, ontology=0]
  - index_missing_weyl               BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=2, ontology=0]
  - index_velocity_witness           COMPARED(chi2=[6588228741730395211/18446744073709551616, 3294114370879476411/9223372036854775808] (~[0.357149, 0.357149]))  [assumptions=3, ontology=0]
  - kids_reference_lower             CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - kids_reference_upper             CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - overlapping_des                  BLOCKED(UnknownDatasetDependence): `des_y3_s8` and `des_y6_s8` both read the shared lineage origin `des_shear_catalogue`, so the joint comparison would count it twice  [assumptions=6, ontology=1]
  - overlapping_planck               BLOCKED(UnknownDatasetDependence): `planck_primary_s8` and `planck_with_lensing_s8` both read the opaque lineage tag `benchmark.planck_pr3_commander_tt_simall_ee_low_ell`, the shared lineage origin `planck_2018_cmb_likelihood`, so the joint comparison would count it twice  [assumptions=6, ontology=1]
  - screen_des_y6                    COMPARED(chi2=169/36)  [assumptions=4, ontology=1]
  - screen_joint_cmb_lensing         COMPARED(chi2=169/144)  [assumptions=4, ontology=1]
  - screen_planck_primary            COMPARED(chi2=361/256)  [assumptions=4, ontology=1]
  - weyl                             UNASSESSED(NoCatalogueEntry): Weyl-potential response Sigma(k,a), nonlinear power and survey windows  [assumptions=0, ontology=0]
