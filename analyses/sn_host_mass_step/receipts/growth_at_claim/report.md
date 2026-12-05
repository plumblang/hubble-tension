# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-1844858fa78f5311d50788cb5fbc9a92d286f55d803759b114b64308aee8368f`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `a84e0dc61c888f5ff084a4901af801089c844d923863aa98e209bc697d644e1c`
- Inputs SHA-256: `abc755a8d7def2635d2f0f5edd653badc50f5db752a5550b94e0f13a7c11e17b`
- Body SHA-256: `96e3133a2c26967c4a3f8fde79a5bb66f0dfc7583e9e9c9a81c33212f21782d5`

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

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=155584057443345718507006646457208101219/680564733841876926926749214863536422912 dimensionless (~0.22861))  [assumptions=14, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=5221189319305855788838500992410399110421875/7646825349447329150948954178206695247839232 dimensionless (~0.682792))  [assumptions=7, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=1849490791442230111223189547130241792515625/1605653654294204866190571715630682028430589952 dimensionless (~0.001152))  [assumptions=6, ontology=0]
