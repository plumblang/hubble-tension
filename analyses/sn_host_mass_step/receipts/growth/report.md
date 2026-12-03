# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-4051ca6cf3e5b80504f5dfab98a482c223a285156ef91a66139a63ab748dbe73`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `96229b3977bf1bb236e547376bce0a2b30321e91468883ed05fbbef51c91d360`
- Inputs SHA-256: `8ae8cf548298ea7ece74b7a0fab0d74ec2914672b548cfe0b9f2cbf5f958a88f`
- Body SHA-256: `71671ad8ee816a1c0db3e3eb5efbb101adbb4b67e69b52a3211ada2fac732a2f`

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
