# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-7aa3568161dddaf8cb58e0808f5ef01cee5021c692cfdf5fbe6f37660fa67ce7`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `ce47f0a5bd0ada0a5adb3c1be49a367de8201a103e6e23f4664e08a005f7ff09`
- Inputs SHA-256: `00b6906bbfe7c8b1b4319a715cf4d265e4413b3e722d0502330b742bc809ae6e`
- Body SHA-256: `867cc1d2ea0c68c860d11133b45005d7d8abaec2d5a84ca3e471b047387ecc98`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=0, candidate_assumptions=4, price=19
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=7, ontology=2]
