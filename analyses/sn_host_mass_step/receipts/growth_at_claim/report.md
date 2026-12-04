# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-0b88394aa2dd4c668c1756933d6b285b1e88ac157bdb813115c70e54dc27983b`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `5888620b14addcb981eaa89e755acf2f880f716aeeb6c113bfcf6cffa4a90f71`
- Inputs SHA-256: `2ce8a885ca5968231f13e8b54b3fcdd4b767d4b29a8959337c24f39a36238582`
- Body SHA-256: `2698b125d68996481f2af54a70c688b6f491ab241b94befdb6a03c4a2215c7ad`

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
