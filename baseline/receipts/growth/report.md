# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-7a40b04e6e9cad544735e757e5cd40778e4300771db5bc670718bde201520eb2`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `792858871dd123c3dca80b9ba36f068e90b502f26482c981f0b567f0a687c50c`
- Inputs SHA-256: `1fb70fbdccc7d6c913288ddcf9f77476d9672e66e341626f8ee2869ca465118b`
- Body SHA-256: `adf1fbd64c2c487de973a47dcd615a2d78a75b988952a3fa3776eeb3a2ec9a46`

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

  - std.cosmology.hubble_companion_growth::global_joint COMPARED(chi2.hi=350749477747278361617955983836989746306547444070370241/147792891573450226700429425023601404079686522475905024 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.hubble_companion_growth::growth_desi COMPARED(chi2.hi=127961459845000679756184640130164675765625/238963292170229035967154818068959226494976 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.hubble_companion_growth::shear_s8 COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
