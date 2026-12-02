# Plumb Receipt: `ladder/robustness.plumb`

- Attempt: `attempt-54ae30f0b50cd61913305f4a81b8b0cc69d3124aa185326b0c45b25a6e28f147`
- Target: `ladder/robustness.plumb`
- IR SHA-256: `e938e8157b07bf8860554e06ecb41345d626bc5234b1bbf6eb88ebeb2be5bc17`
- Inputs SHA-256: `aefb57a5c5a4308c972b8bb4b6ad9cd24c12e3210f59527e3fcc517bc3a2fac1`
- Body SHA-256: `c0a7384b1d7c11b9ba870c9b73771eae9ccb41491e03bc0126a2a1a021120498`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 1 |
| `compared` | 1 |
| `conditional_result` | 1 |
| `conflict` | 2 |

## Findings

  - cchp_at_central_rate             COMPARED(chi2=[0, 41209/14884])  [assumptions=14, ontology=5]
  - cchp_far_corner_exceeds_naive_budget CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - h0dn_cmb_through_covariance_box  CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa_h0dn,h0dn_covariance_sensitivity]; joint chi2 >= 38056561/776981  [assumptions=16, ontology=5]
  - r22_cmb_through_reddening_box    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa,r22_reddening_box]; joint chi2 >= 254016/11645  [assumptions=17, ontology=5]
  - shoes_cchp_overlap               BLOCKED(UnknownDatasetDependence): `shoes_jwst` and `cchp_trgb` both read the literal value of `ngc4258_maser`, so the joint comparison would count it twice  [assumptions=16, ontology=5]
