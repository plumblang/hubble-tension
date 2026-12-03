# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-01d260b1ba0b414cab645a3d7e0920d7ee6a56180d219f238339c0f3437c3ed7`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `4e45bd6f7a042edf2231fa1addace808a3f057e11259434b6ef033e092e23eae`
- Inputs SHA-256: `c9ab924abef260be0a1e1ca8d6a4a9e015f1e72ad0c2f810ca3f1d687d7617e9`
- Body SHA-256: `aa2abb95c2479c852490881206a6594c15f11f9f7a6202d2417c7acf877e793c`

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
