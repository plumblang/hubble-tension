# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-fe7f6f0c26bfad88d30fa0f72ae358784553a6ad6b38f27874532b5f775c7680`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `d53af8be263d500b64430f59ab4d9e0f0bc01848db35cbc8cd4b7a62cbfb1fd0`
- Inputs SHA-256: `b41d96a0a761eda584ea92c72350529c1634946c47bedc7ca53fa0c11964c3fe`
- Body SHA-256: `c815bb08c9cb12a485e66b834adaa238061ecb579eba761bc97029cae60d2e8a`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=9, price=3
- Fixed Parameters: `little_h = 0.73264`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=7, ontology=1]
