# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-14aec4cd294cda3affacca4df6b8f669006e8432920e0002ad4badfb84614463`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `52f109e4088340c774ac978ddb36459bbe7aa2f6777b3c58bdba63f1c17b9cc9`
- Inputs SHA-256: `4708e8a3f9a21dd60cb026fd5d6b8389a002045e28781127d1d499b5c8982517`
- Body SHA-256: `b8e17c4f2ada4db94d79bb232aa18a6e8b08b3c6e7372ab2001bd8b9fca24207`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=1, price=0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=14, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=6, ontology=0]
