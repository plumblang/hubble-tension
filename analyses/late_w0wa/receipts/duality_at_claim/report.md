# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-7130e684b2f4b780fd423fd0834afc3a6c9cc7fd7fb1a1806c1536f70efb1053`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `6ca884340b6a571bc5d471e42b6a0141b3e66150372a57be9503175ec6ae58f3`
- Inputs SHA-256: `27daa51df84f46e090f91e58906bb5710b9e10ba74b53cd348c3b9eb9be9ca06`
- Body SHA-256: `575dc3487392ac4c6209b394fa09def4a6017b913188c1775a3d4ed089c1d1d8`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=0, candidate_assumptions=4, price=19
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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
