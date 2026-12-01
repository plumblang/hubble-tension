# Plumb Receipt: `ladder/dovekie_claim4.plumb`

- Attempt: `attempt-f20fd8942e8cf5a5f11bef47ca9419fc72c1af9313e43b66a7c506eeecc6ecbc`
- Target: `ladder/dovekie_claim4.plumb`
- IR SHA-256: `05b478cbd5ff5429264e6c7f231b57974748205b9db2f948018254fe624761fe`
- Inputs SHA-256: `6fc76d1102d79b1b10d883e3f06a60ef4b9eaf0e2040b13c01d5f611d5c8c580`
- Body SHA-256: `dceaa399c557eb0b3410aad7329184bdea5f79aa8467c593c3c52fe93e82c617`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 5 |
| `conflict` | 1 |
| `unassessed` | 1 |

## Findings

  - cpl_cmb_damping                  UNASSESSED(NoCatalogueEntry): Full CMB damping tail with a versioned Boltzmann backend  [assumptions=0, ontology=0]
  - dovekie_cpl_common_pass          COMPARED(chi2=[273047541574922773517/9223372036854775808, 546095083150080855101/18446744073709551616] (~[29.603874, 29.603874]))  [assumptions=4, ontology=1]
  - dovekie_cpl_free_legacy_pass     COMPARED(chi2=[129846149235852211699/4611686018427387904, 129846149235892287193/4611686018427387904] (~[28.155895, 28.155895]))  [assumptions=5, ontology=1]
  - dovekie_des_only_schur_pass      COMPARED(chi2=[457209910021642275099/18446744073709551616, 457209910021795762619/18446744073709551616] (~[24.785399, 24.785399]))  [assumptions=4, ontology=1]
  - dovekie_lcdm_common_point        COMPARED(chi2=[683535435712496584191/18446744073709551616, 21360482366024934837/576460752303423488] (~[37.05453, 37.05453]))  [assumptions=4, ontology=1]
  - dovekie_lcdm_common_tight_conflict CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=10, ontology=1]
  - dovekie_lcdm_free_legacy_pass    COMPARED(chi2=[526920944744735869833/18446744073709551616, 65865118093116292467/2305843009213693952] (~[28.564442, 28.564442]))  [assumptions=5, ontology=1]
  - dovekie_requires_calibration     BLOCKED(IncompatibleConditioning): `dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=2, ontology=0]
  - dovekie_split_des_overlap        BLOCKED(UnknownDatasetDependence): `dovekie_split_sn` and `dovekie_des_only` both read `dovekie_split_values["value"]`, so the joint comparison would count it twice  [assumptions=3, ontology=1]
