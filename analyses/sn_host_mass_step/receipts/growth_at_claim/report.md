# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-0e87569b8412613ede75b76be1ede31961bdee1504a284119b9cde72ef41f687`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `f1c8aabb8295d84e533e801d3c8f3d7f3c03c923d5f75175c33cac223376e33c`
- Inputs SHA-256: `4784b79d7e79655db86fe042072a735cf8602170506becaeb6e1747318f8cbb9`
- Body SHA-256: `bd2a8daecf7f772b07042e97f47e81e8f76b873d5ba19a563cd215cab269ed35`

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
