# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-60fa17750f22f9de8b5be8aabed2d4e7600c073323c26b55cfe6f6fe1bda2259`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `3b3197561d647698381809636f4d3a790d57448188760ceb4052412ba61e6dc4`
- Inputs SHA-256: `b7c3bf32701f27d51c02be2907329f4b723a1d514191734b8a465c4b91745e47`
- Body SHA-256: `1d78c44a29154575bdd90be294fdf6e2522f4e47802e66ba112b19ba5cacdd4a`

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=7, ontology=2]
