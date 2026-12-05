# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-0f20a7532a20906f9ead00e8aedc8ad73d481f3bd26f39af1e39f6d92a882d55`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `f4c25adffdfb36e141ef407e4d7e84baee78bda9c7dca5642b0f7c22b4176d26`
- Inputs SHA-256: `2cdc4c12084abe8a3861a6ebb036a0153177211308412a97d4dd3a28a761cb2f`
- Body SHA-256: `34e46c468d8a168b37ff94996bda3e5ea2fae5f2fcaff82454ed2b678602afaa`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=98, dropped_assumptions=2, candidate_assumptions=11, price=107
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, mass_coordinate, zt
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=7, ontology=2]
