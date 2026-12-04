# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-8daad16dcc60250f0f3acdebd658a3dfbbb6d30f8d13cb4669478566bcfb0a44`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `305c19e602106154cd81ec4663bd6828642190053e7eefb32c7c0e45ef51c931`
- Inputs SHA-256: `8024122e8d47c24ee5ff57a3104b128bd6bccbf28ca5ad50a6ccebbb6092be8f`
- Body SHA-256: `d0c11ed45a3a81847ad843438dfbb16dc4298ade0bc5c5aaa07c6dc59c0d35f7`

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
