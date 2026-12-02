# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-4e65c5a0c131bb7dc977711340069e23cad3e9a216d2b25889c6f97116177e32`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `a4a92fbd6484687bab9508491e831ad7e3adcef2f937e035120f6c67cccffc24`
- Inputs SHA-256: `22f1c8e38de06509e9bb09e0b22af59c4f8b16bddc8b144a77335786cc0d44ae`
- Body SHA-256: `7e93246bfeac828016b1dc42531eff04ac7ac5b88278e7167c709e2c6a06eb69`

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
