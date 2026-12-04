# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-05a352fb6072eafad8b8407e4a30af5f15b038d56a8910b506821a04578f187c`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `a84e0dc61c888f5ff084a4901af801089c844d923863aa98e209bc697d644e1c`
- Inputs SHA-256: `abc755a8d7def2635d2f0f5edd653badc50f5db752a5550b94e0f13a7c11e17b`
- Body SHA-256: `e9465851f9c19de8fa5c7932f6029e536aa0a7c2d64ff42ba51cdf1b73dc13c0`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=1, price=0
- Fixed Parameters: `little_h = 0.73264`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=1031096383891104886836595269064373831405224390625/4510281114912421469129315949206585817861527175168 dimensionless (~0.22861))  [assumptions=14, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=652648664913231973604824157117990618734375/955853168680916143868619272275836905979904 dimensionless (~0.682792))  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=1849490791442230111223189547130241792515625/1605653654294204866190571715630682028430589952 dimensionless (~0.001152))  [assumptions=6, ontology=0]
