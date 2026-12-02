# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-3867d67d68ac89902139cc2014666133cec2d873d3640d484d2e2a4316dc194a`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `49d8f2eabe74c53e55cc81f0bb0e40e97e6ed847fa3c9769bdace7012de545b0`
- Inputs SHA-256: `1c3bbe06798b95b2d37aa638cfeef03ad32d0602cdab203ff1377f3b911cb147`
- Body SHA-256: `44a6474c43e809dd954f7f6a300b657d23dc2d7cca3182f002f1b72ca867746b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
