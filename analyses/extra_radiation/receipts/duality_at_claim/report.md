# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-ff05aa6798937ed7bf78fc15c0c738ae1b10f0f908db66901d962c19425e59a7`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `1652aa5a5cbe718dfaad2210c522aa6b776f988b81ff2e6c252085c35d390de7`
- Inputs SHA-256: `16d3e760c3f2d2dd53efc08b55e295cbe8d92b72b1fd5a3802441843b4d41e54`
- Body SHA-256: `e0a7a990485c49deae2c3a3afa7c1040e73c43e3af8df1190bf6ca37ccb130a0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=2, candidate_assumptions=13, price=12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02235638308`, `cdm = 0.1146573917`, `little_h = 0.6686827166`, `neff = 2.833508707`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
