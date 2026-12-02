# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-c2bb12dc844bfed4594162a3670acceb18c6249092eff7916000894e6b8648f9`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `94034632c1090c7fdbe36a117ab61820fd76c47fe217eba4dc402c614065678d`
- Inputs SHA-256: `e106533f4af581e48cbd6353aaa2c6692d393738ca8dee2d665105d434e7647e`
- Body SHA-256: `8d7f96a6a0c667a1d2df43e0dce5f9159e1947cb3cabd9142026b6eae7b12911`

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
