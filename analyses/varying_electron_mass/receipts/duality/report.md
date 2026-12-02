# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-c6c89b68511a846f90c3900fd3e3ab5c1aacdc2647bb8989ecda31d9c06af9cb`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `d31255a4a84320d4b0dad728acd5efa876510827ad6951a2ed22bba7665b4335`
- Inputs SHA-256: `ccd988a012578f4582fa2ce712cee7472c722f9e85696a1eddab704b05950339`
- Body SHA-256: `d613086a2c0d8160fdf78199e6aa54fe0646293c2a61c9f2eedfdb9be52a700d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_2026_duality_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
