# Plumb Receipt: `ladder/robustness.plumb`

- Attempt: `attempt-abac2ea1b441`
- Target: `ladder/robustness.plumb`
- IR SHA-256: `abac2ea1b4415ee8cdc5311b686b7fd79a9a88926ac5ee7d2621d82397400566`
- Inputs SHA-256: `277a5e5ef0668ede77ff868591fb14e456ac4af2e33f9b1b5563af5e47f960d4`
- Body SHA-256: `ed150b361e10bf69b9d6f54061334f2240933fd512b1f20c77d614abe934b286`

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
  - h0dn_cmb_through_covariance_box  CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_covariance_sensitivity,cmb_spa_h0dn]; joint chi2 >= 38056561/776981  [assumptions=15, ontology=4]
  - r22_cmb_through_reddening_box    CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [r22_reddening_box,cmb_spa]; joint chi2 >= 254016/11645  [assumptions=16, ontology=4]
  - shoes_cchp_overlap               BLOCKED(UnknownDatasetDependence): `shoes_jwst` and `cchp_trgb` both read the literal value of `ngc4258_maser`, so the joint comparison would count it twice  [assumptions=15, ontology=4]
