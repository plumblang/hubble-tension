# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-e23e04b125055c3b36f68143a706367e833039e5c15997dad3d282c1857bf25d`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `5530cb31d4d6a00b93e148d3a886839f427bb239ac28026551cfb207553ca701`
- Inputs SHA-256: `bf22b266a3404b44889222696fb049c1e785baae38280c516182e210bb0e776c`
- Body SHA-256: `28cf4a8108acd8b978c398954c1dd13fb329560c42e200fbb5fc8a58421748c8`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=1, dropped_assumptions=0, candidate_assumptions=1, price=1

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=1031096383891104886836640490246394397912744390625/4510281114912421469129315949206585817861527175168 dimensionless (~0.22861))  [assumptions=14, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=652648664913231973604824157117990618734375/955853168680916143868619272275836905979904 dimensionless (~0.682792))  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=1849490791442230111223189547130241792515625/1605653654294204866190571715630682028430589952 dimensionless (~0.001152))  [assumptions=6, ontology=0]
