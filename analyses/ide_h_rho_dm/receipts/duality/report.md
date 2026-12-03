# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-38dd286621b8d58b0e4e81ff0e1893bfb961d7519bf4a28226fd807390062a94`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `d1e2e4e07e67081661349351a0d42fe5e12f7f1cd7ad2fe09f93ac3490a68899`
- Inputs SHA-256: `76b41f66b1570f68018733e44a5320c205dc7db3cb3d38eaead6094cef6cb04f`
- Body SHA-256: `ecb0da4d11c5eb37344e5110a611aeaadcf06b4b12b556256441dab0d4936cad`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=0, candidate_assumptions=2, price=88
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, delta0, little_h
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
