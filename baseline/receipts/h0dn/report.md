# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-5dbff33243aa5cecfde73478c5f7262d82b2116a55f490d51ccda6bfdf72452f`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `1cb88d6a418cf1f6717fb82256bc17e057c0f5f5c4f027245109c33055710c04`
- Inputs SHA-256: `c260787104090934a1f16922f1d400749d7d117d91c14e7c5385dcd7683c757c`
- Body SHA-256: `8c36a3920a417f189855e466be09f2628274e0650ebb8c3efb5a26dfb9f7e24f`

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
