# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-df3a38802c534ba526715a0c728126dd1e390f51abbc4e6fa4b13ca8a07722a7`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `130a01aec8fbaf17fe49a4c5e00f5799a4902388af24de5832fd7f33f60043c0`
- Inputs SHA-256: `1e14715a5480ba8fdf6c4f727f4e0f1c6d605ec4933ce3c60b3190543844c15a`
- Body SHA-256: `e8379b502ac635e7d28d58449427e233b258f34686ebe59214800a31544e3d4d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
