# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-f8125e37da7d56fa9acaf568a8e0892ed7eb7366ff4791509057b4fb666c6d40`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `c278d226128d198366297f9f882f2a75b1c95cd29692db8ecb152c5409585d19`
- Inputs SHA-256: `95bfe617a99a825df0692f59518d531216c0b8430df76b425f8186169c7e9bce`
- Body SHA-256: `e1fd311b273b5530623232a2da6f4083942d1e7083f60c4f47c19403e8d47228`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=0, candidate_assumptions=1, price=14
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
