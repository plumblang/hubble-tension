# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-6d15ef72bf88b985554bc4e6326322291fa2af8a9e6d0407096b9ae71ec7828e`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `8151073114bba3556b6a314451cbb3e78cbef7d7bb98fd1812f929f6c5d8e3c5`
- Inputs SHA-256: `5379b984d5aea31bd03e6604151fb50aeb08510f7bb96dabe66ad1ab077ec230`
- Body SHA-256: `fd3566589f7c15bcc87bc1998e130f49f4f91610ffceb91eca95204bea33eee3`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=6, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=12
- Limits Exceeded: limit free_parameters <= 4
- Unused Parameters: M_B, delay, x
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
  - std.cosmology.hubble_companion_h0dn::global_joint COMPARED(chi2.hi=13867576964604538471975760213535580577/664613997892457936451903530140172288 dimensionless (~20.865611))  [assumptions=22, ontology=3]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=7, ontology=1]
