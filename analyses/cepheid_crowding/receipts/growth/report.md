# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-b75a0652f9d1d750942d96b56f4f6b48d0fef127d975ae92363fd7958d9c9123`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `9636ec1887663684145484be165dde7625334eefa287c30127ed730631fa150a`
- Inputs SHA-256: `d4b57b54849bd49189cf50220ed28f390601637f21eb9dbee8654b310a3372f9`
- Body SHA-256: `9c930eb18682d40778cd7c3d1ff5b031d6c9b67355de5b25276768e85ad6bd2c`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=4

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
