# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-763d10caf5b4162dacbfcb9a6486fbd337bdefa2075be57c177026cf54a5cf0c`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `b972f10f8dc4d6597b335c1b590ed718b03832ba3d60cd44fbcfd7d6a42184d8`
- Inputs SHA-256: `4c9ecfde7462993d3bf3343d716c15b7b518d78d4e7bb6df91313201b50b4d9c`
- Body SHA-256: `00b9760c26087706ab582928021bbae2c5624d6141ee5a29eb72f46a65bbd657`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=0, candidate_assumptions=1, price=32
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02279`, `bc = 0.14199`, `little_h = 0.6993`, `pmf = 9.6e-16 T`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
