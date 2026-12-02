# Plumb Receipt: `ladder/dovekie_claim4.plumb`

- Attempt: `attempt-90045b94188daf90044c993aa5e988b4f306af0bb3bc214f03a560fcd870836b`
- Target: `ladder/dovekie_claim4.plumb`
- IR SHA-256: `c3e9267c7b6477dead6633b8cf51cd9c798b9ae10668db766a7a5aa9c8e8d13e`
- Inputs SHA-256: `501550dcfed67f6fbf52ae60fff63557808ca8810f95c271bbde07284bafd894`
- Body SHA-256: `6a25b760d701dfd406b81c775b08688fb3d38ed4bdedceca21bc53d7ef72c270`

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
  - dovekie_cpl_common_pass          COMPARED(chi2=[34130942696865338769/1152921504606846976, 546095083150080986777/18446744073709551616] (~[29.603874, 29.603874]))  [assumptions=4, ontology=1]
  - dovekie_cpl_free_legacy_pass     COMPARED(chi2=[129846149235852154851/4611686018427387904, 519384596943569308031/18446744073709551616] (~[28.155895, 28.155895]))  [assumptions=5, ontology=1]
  - dovekie_des_only_schur_pass      COMPARED(chi2=[457209910021642203089/18446744073709551616, 228604955010897924471/9223372036854775808] (~[24.785399, 24.785399]))  [assumptions=4, ontology=1]
  - dovekie_lcdm_common_point        COMPARED(chi2=[85441929464062059637/2305843009213693952, 341767717856399038589/9223372036854775808] (~[37.05453, 37.05453]))  [assumptions=4, ontology=1]
  - dovekie_lcdm_common_tight_conflict CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=10, ontology=1]
  - dovekie_lcdm_free_legacy_pass    COMPARED(chi2=[263460472372367825605/9223372036854775808, 131730236186232613547/4611686018427387904] (~[28.564442, 28.564442]))  [assumptions=5, ontology=1]
  - dovekie_requires_calibration     BLOCKED(IncompatibleConditioning): `dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=2, ontology=0]
  - dovekie_split_des_overlap        BLOCKED(UnknownDatasetDependence): `dovekie_split_sn` and `dovekie_des_only` both read `dovekie_split_values["value"]`, so the joint comparison would count it twice  [assumptions=3, ontology=1]
