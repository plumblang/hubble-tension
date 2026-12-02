# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-8325efdb638b7b24419433e42b6108880bfd398ecfea20b0a3deb14b0487a71d`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `6c5d58eb624716033058c7adf2e47ad3e0134bac0d1e4f00b3660e3a6243f6a7`
- Inputs SHA-256: `7e5e1f29a87ba989d18e6549b462c529c91f8ac8e56d8c2425df4a5590a9c75d`
- Body SHA-256: `03cf48ae43d5fbc095c7d099eda18d1fe9131cb4131f64d08b9852f02de310b1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
