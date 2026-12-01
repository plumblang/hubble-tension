# Plumb Receipt: `ladder/robustness.plumb`

- Attempt: `attempt-a96284096ffe`
- Target: `ladder/robustness.plumb`
- IR SHA-256: `a96284096ffe6bf348569e2036608882e4e7a55b8cbde8b4cc3cc0e5d79ed3f2`
- Inputs SHA-256: `a5aaba911c38b05fa734a211c8eb5c21d009e134ecad40ad85128be398fa0a22`
- Body SHA-256: `f832d60674d56665b076f90ef2381c818fcc70eb579353738f4ea552539c44da`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 1 |
| `compared` | 1 |
| `conditional_result` | 1 |
| `conflict` | 2 |

## Findings

  - cchp_at_central_rate             COMPARED(chi2=[0, 41209/14884])  [assumptions=13, ontology=4]
  - cchp_far_corner_exceeds_naive_budget CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - h0dn_cmb_through_covariance_box  CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_covariance_sensitivity,cmb_spa_h0dn]; joint chi2 >= 380689/7786  [assumptions=15, ontology=4]
  - r22_cmb_through_reddening_box    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [r22_reddening_box,cmb_spa]; joint chi2 >= 254016/11645  [assumptions=16, ontology=4]
  - shoes_cchp_overlap               BLOCKED(UnknownDatasetDependence): `shoes_jwst` and `cchp_trgb` both read the literal value of `ngc4258_maser`, so the joint comparison would count it twice  [assumptions=15, ontology=4]
