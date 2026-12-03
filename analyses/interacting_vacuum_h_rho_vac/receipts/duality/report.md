# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-586eaab66ab7a8e924291095677b5d593c49843c1b86b039c4ca5a0b304d3614`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `fc38a428a68676983318f08aa57e0d3a83890a91a9666b778386acd762119071`
- Inputs SHA-256: `cd3ad5b4e6c65a176a2285bcf1d572a8e1d0621058abb58cd8dd206f4e01272c`
- Body SHA-256: `b7346ae57b061286d0df40fdc19c292d2b5784365af033ecdcb34c651ed6999b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=193, dropped_assumptions=0, candidate_assumptions=6, price=199
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, beta, delay, little_h
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
