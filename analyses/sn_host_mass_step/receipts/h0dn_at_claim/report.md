# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-55bf06fcc0e9a531d5ce06642f7c9aa83a6e8042408fc7cea47cf39063032493`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `31deaea25f52aeac32e6c1549a8a0b874521bfbcbd3c8c548b0a76cbd41568be`
- Inputs SHA-256: `31c74de8ed65678fd5194f0a2ae6f1afae3e5691fde1159a1ee83c80420dd657`
- Body SHA-256: `bbed7614aec057503e6f0e4f65ce5dbb929ac6b964b66925a1ae3b7097b9f135`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=4, price=6
- Fixed Parameters: `little_h = 0.73264`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 1 |
| `conflict` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 266590790974525329952912107535649041823/10633823966279326983230456482242756608  [assumptions=14, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [planck_pr4_camspec_compressed]; joint chi2 >= 67683656021466029000528103792118395283097346307724921772465938104554356156469968289/655916841683280156681209354199305563258234240005492931821568000000000000000000000  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [planck_pr4_camspec_compressed]; joint chi2 >= 67683656021466029000528103792118395283097346307724921772465938104554356156469968289/655916841683280156681209354199305563258234240005492931821568000000000000000000000  [assumptions=34, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=366497435084483884088893489993889768093/42535295865117307932921825928971026432 dimensionless (~8.616313))  [assumptions=11, ontology=0]
