# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-68701cf32c82cf5ea27ff805a978d4139ffdd7abc2f1bc247c209c9ef2e5c502`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `4b5b3b7de4b725d2e36ad10f7df3ce514564bf5dd433233177f95f743618be27`
- Inputs SHA-256: `d1fd35c71657fe92c02c7a39440d3cfdeb154e465a62d19f68acdacfb41cf4d9`
- Body SHA-256: `464d9131e16bff7a24a8c08eb285ea38ff6117d58534a06320f4afad5b1a3576`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=15
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
