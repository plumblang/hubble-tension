# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-fe69dcea47b27256aad42a6cb8095ef57ca8457f1b776fdf2803870136f88fb0`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `22a9e4598e302de383182b8062b1c5f00cb24dc4e4900cf62c58d4bfbc209d91`
- Inputs SHA-256: `188fa1329f74ae1bb368c0d1310716362354c0c9c6aeb697cc63d79093a1f03b`
- Body SHA-256: `92e5a39d2632eecda23d47955acc0f667d4a22f14f1e7564af427d8a95792022`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=7
- Unsatisfied Conditioning: stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=13, ontology=2]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=323188070196432535387418677142699014379/21267647932558653966460912964485513216 dimensionless (~15.19623))  [assumptions=22, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=8, ontology=1]
