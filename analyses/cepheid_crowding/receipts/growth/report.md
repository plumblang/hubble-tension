# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-e0f23e64a523a17be6cf34b7e834470dd4d08bcf320a81ed2397fa15c7526f73`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `c1a4f4fcea275dfac8a25724b9c62eacd397fcc70ce603311ed085c454cf4669`
- Inputs SHA-256: `c09e11bab2327a8d3bc3ab845f12c112994d9b944f41060a812711112d90a4da`
- Body SHA-256: `95665a59b10d5fa991fe045dc603eecb7554f127615eafc7b7e4302b1b0668ec`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=4

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
