# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-0e1d8a4cf1e41dcc1230df8bc04d3e30794cf7ab2367b9329acdea22b97bd1be`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `9f92fe3cd26daf4dec826e4bb4e042b716db81aed2ee744e9bd48e2024264a15`
- Inputs SHA-256: `32291f450868831ab33238227fee543052ea4dbd02ffa2a5b5f4d86f6ce2ba2f`
- Body SHA-256: `9121a633d4afb6290e1cc1ac4909cfbce2e85562895827a371413aed4e3d540e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=0, candidate_assumptions=1, price=32
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
