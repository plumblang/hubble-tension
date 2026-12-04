# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-8044e48bbbb9b87fce96d6dc7c39f715d9eae80180398ff25224d12ddfd2321b`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `98f409ed5088cdd51938b7e390bafa1388e814cf98b139b4be3246f531c79664`
- Inputs SHA-256: `19842efe4d55e019bcc1386f5613d8dc9ea020eb0fff02394f3a71caa4142c8b`
- Body SHA-256: `200dba534f1fe5f6e5b80610a6953a043f9fceeb5dca624ba465f543910fa619`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
