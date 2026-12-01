# Plumb Receipt: `ladder/tension_f1.plumb`

- Attempt: `attempt-75d2482acf2f`
- Target: `ladder/tension_f1.plumb`
- IR SHA-256: `75d2482acf2fbfd65f1c8cc1ac7f4ab83233c111e55c3992d07b95e91a0dc62d`
- Inputs SHA-256: `a591b5d53f386b4f26824ccdc1ffe28c751313633bcf357db4e5084bf1245521`
- Body SHA-256: `063b70a2e8b20846136ebd741d1607e1ba99c34c354fc60612fb56096232e39a`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 11 |
| `blocked` | 1 |
| `compared` | 9 |
| `conflict` | 1 |

## Findings

  - four_inputs_25                   COMPARED(chi2=[120370250396633985201/9223372036854775808, 240740500793267970403/18446744073709551616] (~[13.050569, 13.050569]))  [assumptions=14, ontology=3]
  - four_inputs_9                    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [r22_projection,desi_hrd,planck_2018_rd]; joint chi2 >= 191812198157057020887812675096388821611/21267647932558653966460912964485513216  [assumptions=17, ontology=3]
  - omit_bao_25                      COMPARED(chi2=[152487746113017/18446744073709551616, 76243873056509/9223372036854775808] (~[8.2664e-6, 8.2664e-6]))  [assumptions=13, ontology=3]
  - omit_bao_9                       COMPARED(chi2=[152487746113017/18446744073709551616, 76243873056509/9223372036854775808] (~[8.2664e-6, 8.2664e-6]))  [assumptions=13, ontology=3]
  - omit_early_ruler_25              COMPARED(chi2=[229075434593031/576460752303423488, 7330413906976993/18446744073709551616] (~[0.000397, 0.000397]))  [assumptions=12, ontology=1]
  - omit_early_ruler_9               COMPARED(chi2=[229075434593031/576460752303423488, 7330413906976993/18446744073709551616] (~[0.000397, 0.000397]))  [assumptions=12, ontology=1]
  - omit_flow_25                     COMPARED(chi2=1554982244845881391/44504294845559100000000 (~3.4940e-5))  [assumptions=13, ontology=3]
  - omit_flow_9                      COMPARED(chi2=1554982244845881391/44504294845559100000000 (~3.4940e-5))  [assumptions=13, ontology=3]
  - omit_ladder_25                   COMPARED(chi2=[89778786604425257/18446744073709551616, 44889393302212629/9223372036854775808] (~[0.004867, 0.004867]))  [assumptions=14, ontology=3]
  - omit_ladder_9                    COMPARED(chi2=[89778786604425257/18446744073709551616, 44889393302212629/9223372036854775808] (~[0.004867, 0.004867]))  [assumptions=14, ontology=3]
  - r22_as_independent_marginals     BLOCKED(UnknownDatasetDependence): `mb_projection` and `flow_projection` both read the literal value of `lmc_deb`, so the joint comparison would count it twice  [assumptions=10, ontology=0]
