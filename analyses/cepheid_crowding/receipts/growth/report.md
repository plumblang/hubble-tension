# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-b6d50c3892693784902e9b5b36bba07476162c6fadc39c6966f31b3fa4522218`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `c1a4f4fcea275dfac8a25724b9c62eacd397fcc70ce603311ed085c454cf4669`
- Inputs SHA-256: `c09e11bab2327a8d3bc3ab845f12c112994d9b944f41060a812711112d90a4da`
- Body SHA-256: `36b74659dbeb38596b46025e869481d73308ae929b4dcb2440fb3c9459881877`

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

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=403787561138589470794118327780757786605/170141183460469231731687303715884105728 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=2047383357520010876098925015692123536703125/3823412674723664575474477089103347623919616 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
