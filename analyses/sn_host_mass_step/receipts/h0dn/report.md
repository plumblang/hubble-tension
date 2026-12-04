# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-8f578e3cd5b0ec35505f357cab0fff8a8e47afe1739a31c3519fee61d5aa81d2`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `e43f424b7253784abcf1f3a95d6ce8906f50276dc933d53eb857010c61340195`
- Inputs SHA-256: `f03a73d706ebc22ba555cf47c51ec019b20f2fab26d593aa2cd7b2384514cb34`
- Body SHA-256: `c53b061e186bde5cf53cc73d880ace396b75fa56c4f41147fd384b812a9e38f5`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=4, price=6

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 3 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [h0dn_v00_h0_mb,planck_pr4_camspec_compressed] force h0dn_v00_h0_mb above its budget  [assumptions=34, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=16404177600785672539865488607339234528619457731293/307491487985419573154792830391086235706243984392192 dimensionless (~0.053348))  [assumptions=11, ontology=0]
