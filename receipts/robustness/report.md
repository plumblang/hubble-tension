# Plumb Receipt: `ladder/robustness.plumb`

- Attempt: `attempt-59c1995b7ffca4df401a2351d29e77bdd38baeb1816af89f6d3c5821c6ee4dab`
- Target: `ladder/robustness.plumb`
- IR SHA-256: `a84a7b39595e68eada0c468719adf101f716576a50a67e5ea9346470e4ab34e5`
- Inputs SHA-256: `9d9837115b7ed04dd88ce88a5174307026a7e548fe804e0804a65833450ff5b1`
- Body SHA-256: `9cd72f840dcfce3838a1ff6babcbf92e5ec269e2f7d2fdc3879300a8ca3daede`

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
  - h0dn_cmb_through_covariance_box  CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa_h0dn,h0dn_covariance_sensitivity]; joint chi2 >= 38056561/776981  [assumptions=15, ontology=4]
  - r22_cmb_through_reddening_box    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa,r22_reddening_box]; joint chi2 >= 254016/11645  [assumptions=16, ontology=4]
  - shoes_cchp_overlap               BLOCKED(UnknownDatasetDependence): `shoes_jwst` and `cchp_trgb` both read the literal value of `ngc4258_maser`, so the joint comparison would count it twice  [assumptions=15, ontology=4]
