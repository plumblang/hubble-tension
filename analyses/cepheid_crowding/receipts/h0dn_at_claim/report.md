# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-331b273f61719f482f80c456d1dfd9ab39bc6542816c57934262fac892a81d01`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `6d9905017e170a4549bbffba54423d221b1c4d9427dcc118cd44cf3b6fdb1861`
- Inputs SHA-256: `70c0912cce0dee38d046984cb973e80525ab4f09cb4ca25f5140d420a7a280f3`
- Body SHA-256: `ac0861edbc41c1f3879763861a52cf3f26d925c3b639937f91b38d67d549bbe0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=4
- Unsatisfied Conditioning: stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=323188070196432535387418677142699014379/21267647932558653966460912964485513216 dimensionless (~15.19623))  [assumptions=21, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=7, ontology=0]
