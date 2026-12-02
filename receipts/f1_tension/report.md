# Plumb Receipt: `ladder/tension_f1.plumb`

- Attempt: `attempt-02620fe7276e27f937f30139ee1d2990abe6796e6d5a36e390a46a6ce5bff31f`
- Target: `ladder/tension_f1.plumb`
- IR SHA-256: `b1f263fbfdef6c19e23aadf07f100d27707d4f324316bc808d817d5d600e8b20`
- Inputs SHA-256: `105a0c7334b280ef6bc3da7b0d4f503fe793e38bdb17a0895d9e471e6fa23508`
- Body SHA-256: `c7c521ecdfff1f282a4c4b9637db67717384619e41beb7aae8102d9c18511598`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 11 |
| `blocked` | 1 |
| `compared` | 9 |
| `conflict` | 1 |

## Findings

  - four_inputs_25                   COMPARED(chi2=[120370250396633985201/9223372036854775808, 240740500793267970403/18446744073709551616] (~[13.050569, 13.050569]))  [assumptions=15, ontology=4]
  - four_inputs_9                    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_hrd,planck_2018_rd,r22_projection]; joint chi2 >= 191812198157057020887812675096388821611/21267647932558653966460912964485513216  [assumptions=18, ontology=4]
  - omit_bao_25                      COMPARED(chi2=[152487746113017/18446744073709551616, 76243873056509/9223372036854775808] (~[8.2664e-6, 8.2664e-6]))  [assumptions=14, ontology=4]
  - omit_bao_9                       COMPARED(chi2=[152487746113017/18446744073709551616, 76243873056509/9223372036854775808] (~[8.2664e-6, 8.2664e-6]))  [assumptions=14, ontology=4]
  - omit_early_ruler_25              COMPARED(chi2=[229075434593031/576460752303423488, 7330413906976993/18446744073709551616] (~[0.000397, 0.000397]))  [assumptions=12, ontology=1]
  - omit_early_ruler_9               COMPARED(chi2=[229075434593031/576460752303423488, 7330413906976993/18446744073709551616] (~[0.000397, 0.000397]))  [assumptions=12, ontology=1]
  - omit_flow_25                     COMPARED(chi2=1554982244845881391/44504294845559100000000 (~3.4940e-5))  [assumptions=14, ontology=4]
  - omit_flow_9                      COMPARED(chi2=1554982244845881391/44504294845559100000000 (~3.4940e-5))  [assumptions=14, ontology=4]
  - omit_ladder_25                   COMPARED(chi2=[89778786604425257/18446744073709551616, 44889393302212629/9223372036854775808] (~[0.004867, 0.004867]))  [assumptions=15, ontology=4]
  - omit_ladder_9                    COMPARED(chi2=[89778786604425257/18446744073709551616, 44889393302212629/9223372036854775808] (~[0.004867, 0.004867]))  [assumptions=15, ontology=4]
  - r22_as_independent_marginals     BLOCKED(UnknownDatasetDependence): `mb_projection` and `flow_projection` both read the literal value of `lmc_deb`, the literal value of `ngc4258_maser`, so the joint comparison would count it twice  [assumptions=10, ontology=0]
