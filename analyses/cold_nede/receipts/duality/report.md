# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-0887bf92e39a373d558a2ce1e67fef88252db00f1c836218c5008067fc7d99ac`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `dafb141ac72ab291620f0a0b5f0c9c9da7ae51a230cac710b4cd70c014d5d58c`
- Inputs SHA-256: `00920fa920adc2dd6da9ab3400b08336484e543920b91c2f8fedb767348cb518`
- Body SHA-256: `782333040af829989861f42426b97fda0f37ce5800c7d7afa712af923fde09a4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=0, candidate_assumptions=1, price=17
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
