# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-19d48df015efe20986cd522b625bb3354819fa2130739d8ef42962452d4aca2f`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `ec1ee2bb798988979ec882cdaddce474cfb6571ccf7d0e5aa2d5601b594b08ee`
- Inputs SHA-256: `44e75fd510bf3129730302dc334f2a37d2048a79cc938691563e08cad4d9e3a0`
- Body SHA-256: `5ee599d21d9874766f5656b0a6e70c2f25d1a30aea8ad79c7e2f91fa929491b0`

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
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=19, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=72877599876115930611651802024511531903630637/11150372599265311570767859136324180752990208 dimensionless (~6.535889))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1646303299117658341836965566710014106988525390625/411047335499316445744786359201454599278231027712 dimensionless (~4.005143))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2.hi=54859517497196409898988881012003074823518517186902269/94497986953695426779196012656664844909183743775735808 dimensionless (~0.580536))  [assumptions=20, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=93, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=9291887717902047960276841326430745193776372340507409/42259883689387233748776058801968792131719247540688100 dimensionless (~0.219875))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=19, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1025200667136299/35184372088832, 8201605337092183/281474976710656] (~[29.137955, 29.137955]))  [assumptions=14, ontology=2]
