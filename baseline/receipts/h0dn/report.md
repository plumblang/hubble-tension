# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-246888d14e3d9c55426ca4ab594eb422bd8ccd7c2bc74bc8cb414b46104d23bb`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `c782b65ffd8e9601ec6bc7b6734015241f23a94af7d593b368b49b191cb0b851`
- Inputs SHA-256: `aef6c966c7160b1578ee76098e1c88b0f44c8c43ed83864f700efe833f946d35`
- Body SHA-256: `88739d3d62f419fddd0b517ceb2f874f04b96ef216bad6a717e8d79b1ce06b7b`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [h0dn_v00_h0_mb,planck_pr4_camspec_compressed] force h0dn_v00_h0_mb above its budget  [assumptions=33, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=10755345824577750481564880509741189510868186791555/153745743992709786577396415195543117853121992196096 dimensionless (~0.069955))  [assumptions=11, ontology=0]
