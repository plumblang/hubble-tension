# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-166db45e5d2ab8913fc3088f20561d22d8dcb74fc37b55136100f27630ab5cd9`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `cfd0bdc39a9f042a0a8adc1c2e1a2a28bdcae39fbc9ebdbd649b3148a77b6f8d`
- Inputs SHA-256: `130572f2214c2788b94d9e2d73f3501ec13eb96430f87333fb159fee7f21c6d5`
- Body SHA-256: `baee46134f178a775150428b65c89cb81a28d78b71f8e10e02a5d560befb8d19`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=3, price=3

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 3 |
| `conflict` | 1 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_companion_h0dn::early_cmb COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_companion_h0dn::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [early_cmb_gaussian,h0dn_v00_h0_mb] force h0dn_v00_h0_mb above its budget  [assumptions=33, ontology=2]
  - std.cosmology.hubble_companion_h0dn::h0dn_local COMPARED(chi2.hi=10755345824577750481564880509741189510868186791555/153745743992709786577396415195543117853121992196096 dimensionless (~0.069955))  [assumptions=11, ontology=0]
