# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-13877abfbf8e1050e0edcdee42f0e844443cd3c5b0192ce19ca8c5f9428d62ed`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `ae8b373d0df9af77d4df8a00744bc3abdf1d32e7196b94b052dc45a6e8c03eac`
- Inputs SHA-256: `092b08e18066a4b94699570550d18861d4187a00456dff76730f98a291accf7e`
- Body SHA-256: `8eb1ac17f20b384ed2754b184d52cb08aa25e9ec91fdfe8c922791f04390ead2`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=3

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
