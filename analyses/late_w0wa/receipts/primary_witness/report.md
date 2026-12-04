# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-ee1193676482350be97267b22fa5aa3c33eaf2e4ad8b6681a64abeb9860dc2f5`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `a32726b5c042a58c79ff6fc6e11e58f6fd0bbaeae49f0e84a239a13b00c61709`
- Inputs SHA-256: `a51be61a468dad14f2fe68c2cf2a316752e47f995b41a8d8c7d0605a012c40c1`
- Body SHA-256: `0f5867fd91e4fcb0c3c896968f91d9b72542a3eb93d6509afe784c6172ef5820`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=2, candidate_assumptions=21, price=21
- Also: `vacuous`
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 8 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=223488855016941002379450468034964292993/680564733841876926926749214863536422912 dimensionless (~0.328387))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=72877599876115930611651802024511531903630637/11150372599265311570767859136324180752990208 dimensionless (~6.535889))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1646303299117658341836965566710014106988525390625/411047335499316445744786359201454599278231027712 dimensionless (~4.005143))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=54859517497196409898243166724032743956852236741853607/94497986953695426779196012656664844909183743775735808 dimensionless (~0.580536))  [assumptions=20, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=95, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=9291887717902047960276841326430745193776372340507409/42259883689387233748776058801968792131719247540688100 dimensionless (~0.219875))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=19, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1025200667136299/35184372088832, 8201605337092183/281474976710656] (~[29.137955, 29.137955]))  [assumptions=14, ontology=2]
