# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-18a39af6a9f0cb0593d4804051c4f071254407e874c4ffccfba973ca8d7e7036`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `f962a7adfbb92d5521debc886f5ae1067d8340a10d5f659d4a69d2d0e8e0eba4`
- Inputs SHA-256: `25b9dea831d2d93bf52fb102969df2d1cdefb99fc7c7e5b9608281c2353d6c30`
- Body SHA-256: `b4a30a35e72074cfe3780daea7600675dd70a69375448f4d53466d7acd2974ae`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
