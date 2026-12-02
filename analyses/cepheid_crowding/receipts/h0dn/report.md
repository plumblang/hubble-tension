# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-5b49df183caec69e68aa1803c08306b7348ccafa34137a97b1681d294ad058bd`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `de024d5a4aaa9f0d542819ed7dc03f3599295f61700f19b6028bd347e51c8605`
- Inputs SHA-256: `052c596b6bc5d6e421a4b5f23d832c710fbcf69c076e6a062a9c6fc86b7d3232`
- Body SHA-256: `4eae992a433ab1749138b4f0128080d33cc33ac3ca19238eec2f08a662adc117`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=5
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
