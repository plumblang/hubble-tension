# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-0edfe43400d74f4edd9124f63f31350245626177d85d4a306815aa32931b38c6`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `175782d40380c544a35455a1fb393a8403cbf77c31b676c6bf73e43550bd3a5a`
- Inputs SHA-256: `5e710ee6b3528d9439361b604d768c36d09bafc98e38dc43d9fd15321d0aa840`
- Body SHA-256: `46eaa160cdc4a3a17116c19d8284b9bd66136a3ae908cbe2aca71b27a815c560`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=28, dropped_assumptions=0, candidate_assumptions=2, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=3]
