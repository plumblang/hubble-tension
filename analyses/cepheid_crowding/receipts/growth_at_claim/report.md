# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-fabaf337cd585fac0a584d8425783768a29e79ec15dd18365e9f739a493680bf`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `2b1c1b6a7f6009f9e3d3d31c461e399ade83062064eb48ad14de8984c12db13d`
- Inputs SHA-256: `bea9e8e7e67fb62d2c083ffad424f1fdda91f69aa31a2cd095acbdfc64dee4fc`
- Body SHA-256: `931e497f5b169fd795de4906a6fca883b417625e4a0872b29eccb1b87deb3f02`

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
