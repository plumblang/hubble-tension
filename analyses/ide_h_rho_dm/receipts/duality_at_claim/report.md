# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-450e9221e1da18bde07479b9b62bd597ce5b46b3ea8cb064445ab2949761f20d`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `df30af6e95a6dd445bb9f74d5b3312187dba9c8f0ea6fe20d12a4bca435bce13`
- Inputs SHA-256: `c3870bfdee6ff543a5acbec8cb48eccecd66df2496a11f9a5825c9ce0046b046`
- Body SHA-256: `0ce8ec637ae57c330c26bc527a390db6cdc7e535d5dd56a95412e6518de208f7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=86, dropped_assumptions=0, candidate_assumptions=2, price=88
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
