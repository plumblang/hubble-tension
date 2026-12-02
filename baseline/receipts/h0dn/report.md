# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-ec07a50f5f9f6426737707eaecccbb4b0bae6fb830899ca704d0b038fef8aadf`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `2df449de6254e4c9c9a7ac8947751b7492da47183cd6b6c97a6cbd1dad3bd4d1`
- Inputs SHA-256: `427a8a1f2b2d2f7bb72519979a2350b6076118d6247f15c00c14e9fc389b64cb`
- Body SHA-256: `bc373182a71e8a47b3ff2d74fab80b2ed093980fef7e65bab15dd87cc717408d`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=5, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=5
- Limits Exceeded: limit free_parameters <= 4
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_companion_h0dn::early_cmb COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_companion_h0dn::global_joint COMPARED(chi2.hi=13867576964604538471975760213535580577/664613997892457936451903530140172288 dimensionless (~20.865611))  [assumptions=21, ontology=2]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=6, ontology=0]
