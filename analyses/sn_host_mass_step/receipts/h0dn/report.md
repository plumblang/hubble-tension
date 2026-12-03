# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-11180cd7997c50cc0b71bdc1c353fbd38ae035811d5f3b0e2a5870114ad609a2`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `f7d3c9379385b76fede28a6cf441f846670695bd706ebfd5b4b7d0083bef2b1c`
- Inputs SHA-256: `7b3de205f2bb15689e4c0ffe5c67a4b365b2527d45cd2dc81a4daca522ad901a`
- Body SHA-256: `152dddc630f21fc0fc38623d56aa57e750c86c01f17a480a285c2ddb18bb5d65`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [h0dn_v00_h0_mb,planck_pr4_camspec_compressed] force h0dn_v00_h0_mb above its budget  [assumptions=32, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=16404177600785672539865488607339234528619457731293/307491487985419573154792830391086235706243984392192 dimensionless (~0.053348))  [assumptions=10, ontology=0]
