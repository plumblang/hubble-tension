# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-97cf24ce464a2451708cba4b9079d74fb89c33a995a1c4bc5c5328f380bda010`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `96700a8280b52bcfc7d76225ed53f0da70fd3acf09d943be487a5528489fb7cc`
- Inputs SHA-256: `0e8066a14c0631cd45ed4179b9254e6699aac3bd98316612d622275071e068ff`
- Body SHA-256: `7260ac7a58cd2b459873326cb5ab3358cba5a77edb46283e551a06000e904905`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=32, dropped_assumptions=1, candidate_assumptions=8, price=34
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
