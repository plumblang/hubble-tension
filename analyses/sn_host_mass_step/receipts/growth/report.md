# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-15cc94f9441470464baf3c6a823e6d731f77161683b196adc7b4881c08294528`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `58d32699815981c09cb006d316d1cac4acf07685e94662b2b7b789a1b8d0569e`
- Inputs SHA-256: `b4713ada73e1cd8830e891c3b94e36f5eb168206746b7eb5b3daf14a1b5bfa25`
- Body SHA-256: `76387c855801abd3154277bc2e1235c808fe3b47ddec9632e88ee0edb3a5f180`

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
