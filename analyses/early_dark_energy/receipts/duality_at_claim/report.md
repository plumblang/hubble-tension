# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-3dd272426b57fa0d5352914840a1f49843a6090b67764c2e02673f77aee39362`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `120dd43457a50b2e8be89496cfe0468d481612656d03164288d3f37f20ababb4`
- Inputs SHA-256: `4478b522e26d9d2c32e602ce9774cc536ef48ddccc010fdab9deb2a6e5a7cac1`
- Body SHA-256: `8f1a4848b076412067ab3e153b248738f215e792eb524594f547795ba153400b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=1, candidate_assumptions=12, price=14
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.022606`, `bc = 0.149966`, `f_c = 0.09`, `little_h = 0.7087`, `log_zc = 3.54`, `theta_i = 2.76`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=12, ontology=2]
