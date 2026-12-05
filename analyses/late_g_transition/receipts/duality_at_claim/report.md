# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-0e31d0f2a73a13b3703256909937d6d1c4105023196657bd21df1a4bd990d7ad`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `346c0c4e25aff1e292c93f6f9a13f335c87e081dc55f82c22747be341932ce35`
- Inputs SHA-256: `7b909924e91d6855ccb48e2a8db4e9bfb8b538bcdee987b0b8f7b754fae697e6`
- Body SHA-256: `c99a0369b7ed8924d4004cef3e3db22a2a5a91d73df564ea40ef64111d6a2751`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=4, price=9
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
