# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-c646f8a15f8bfaf657bf04c2eef43cec63e41dae572dc17b3fd6c8847f7aa0bf`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `86b98be997ad088b99b80812cc4dae7a2d80f7a50bec9beff3ff8aa936127281`
- Inputs SHA-256: `200daefd5dad36a8ba538ed0515f94eaec8ff8bbcb4a25e7e033b5d2f3d21fe7`
- Body SHA-256: `3be33b3cec1abfea5c9eb36eceba0f0f18c771432938f790550faf5ca4b3404f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=4, price=9
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=7, ontology=2]
