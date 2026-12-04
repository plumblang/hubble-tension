# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-422ea6db5b2ded5b6d68fa0f8d4721fdf8c5c1ca1b41e6dfe609e3015be7e976`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `a625b14e9e52688322ed0908c297eb4424226c74365111be3169603beeec98b4`
- Inputs SHA-256: `16710dd972bf7e77acec0fc4ccdcf5a185a8051cdfff6875db467328a01048c1`
- Body SHA-256: `83303d46e13dade84f236765712021fdeb129960f267c26dbc9724be961865d4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=2, candidate_assumptions=13, price=15
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02269756303`, `cdm = 0.1199036898`, `little_h = 0.6949951035`, `mass_ratio = 1.007901667`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
