# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-09703fe719ec4597658798d64dbb411ec2fe6de50829ad3ffee6121a47b23f51`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `8c5519079b845a413076bb5957f1cba1c9705d8b47545bb3e8a85547874925f4`
- Inputs SHA-256: `4b0086d3b510a0f85d06f194823579a1f60c6d3f818c8336ef9a2b3f6f44a849`
- Body SHA-256: `c37d04d421e7511625506c2b924d530a1d2a254c36f4bd04f6aaa8c9fe64e6c4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=4, price=17
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=7, ontology=2]
