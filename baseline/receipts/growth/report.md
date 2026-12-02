# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-f05fb8c8f0c0a56d668f95afe23e774db7559632a19d34bbf03b70abe6c34845`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `8c67ab55fa4a12a5e989ae903ae407f4a081f3f63a5da96c68886afde4f76628`
- Inputs SHA-256: `99c0739713d7bb2a98c0311527a4d44ae1d2b7ab319e902b24f71d91726c31d3`
- Body SHA-256: `6e134ee05f59ecfdd1a73dc45d7a58774f1b4224b7522a42d298ae7b6d126ee3`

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
