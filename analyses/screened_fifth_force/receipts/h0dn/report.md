# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-990a75c77c203eef7705905969d35b1d08578a71c9e42c76b37e675ab89b843f`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `7847ae25363688ca40b9d2e6347a83e7f8e2acf6ed180ce51bb09151c7b9a6b6`
- Inputs SHA-256: `55112500069b63567eae48a735af6d04ea6fb2424284382b3916ed416d10d8a3`
- Body SHA-256: `f4b5b207a8b4ca7d75c24f0bcbef9f04e2f38189c9f1d7b808cb6bf0fb4c3849`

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

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_companion_h0dn::global_joint COMPARED(chi2.hi=323188070196432535387418677142699014379/21267647932558653966460912964485513216 dimensionless (~15.19623))  [assumptions=22, ontology=3]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=8, ontology=1]
