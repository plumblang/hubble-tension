# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-2f7366065ed49591fba7b22241d88807453243153de83b37dc040736c4f55d9f`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `8ebe93707715c7b9ef61087875f46d4074c9e41d14c899dbc95818a853f10903`
- Inputs SHA-256: `adaa51bf00477cd58232116e71e1260d3532b73a41a011c8570cb9ef4ca03db7`
- Body SHA-256: `54658f6dcd0f96af16189d0c0ae632fbda7c74397327c46984dfd4003e0f4920`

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
