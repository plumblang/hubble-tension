# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-c4f36645b140018a5989fcebb641ce2cf11ef4ce295faed81a0e8adb1e172e26`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `443d0b7d197365e4b3170d9788467222dbbc22ebcc03bd9643768b68153bbede`
- Inputs SHA-256: `8460a57d9eb6855bef737b1053567cf4180841b40aa163653eaf0670e854bccf`
- Body SHA-256: `dc4ed0ff18881d6dde4886e525ac0a9d6aa3151ea1220fdb5c59dc19419d66cb`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=197, dropped_assumptions=0, candidate_assumptions=6, price=199
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
