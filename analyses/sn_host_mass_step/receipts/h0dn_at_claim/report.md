# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-a38db245e3e7e6fc86ab922e5ef605dcd3376491daa6e5f7ef05009d11b2930e`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `940a4c7124739dc7d0da65a9f7f2079e027145206e3132892941f890f0109a02`
- Inputs SHA-256: `0152c9f82071c749d2d4c7d27c6aea956683a6feff654e9420f0bae2fe3561b2`
- Body SHA-256: `187c7921f055c3813162734e1c7150988a06166318ce1d24cb226558df1d29e2`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=7, dropped_assumptions=0, candidate_assumptions=4, price=7

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 1 |
| `conflict` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 15674255518604573138372610031264634649509990650256163657/625217673041266174692277275085766639049411838301175808  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [planck_pr4_camspec_compressed]; joint chi2 >= 67683656021466029000528103792118395283097346307724921772465938104554356156469968289/655916841683280156681209354199305563258234240005492931821568000000000000000000000  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [planck_pr4_camspec_compressed]; joint chi2 >= 67683656021466029000528103792118395283097346307724921772465938104554356156469968289/655916841683280156681209354199305563258234240005492931821568000000000000000000000  [assumptions=32, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=366497435084483884088893489993889768093/42535295865117307932921825928971026432 dimensionless (~8.616313))  [assumptions=10, ontology=0]
