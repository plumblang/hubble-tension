# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-d5ae95ee942f6b74d38e0157b9c98aae5748318af1b92959f5c3f23df3e3854e`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `b07fa355a4ccd17f0a9474a20b1e57bc1cc2207b9461ec0a8fb77c775425132b`
- Inputs SHA-256: `bcaa735ec4a7ce6b9e48fed9256ed3e9faf59eeb5fe0ce443b2d871fa43635fc`
- Body SHA-256: `53730003a6889af9e9d659951f87ef43cfd43e1a0fc4792f3451e83df71d90cc`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02259426168`, `cdm = 0.1181630366`, `fluid_neff = 0.02281103436`, `little_h = 0.6843579270`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
