# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-fbcf096661821b5d2de1215381768e597f11f0b6d1ee77295c4935440cdeef37`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `649c0cbc9e91fcc5b2a38a2465e19439b969d64e0b472148a472003819670316`
- Inputs SHA-256: `3020e57eba47087e46b5131e5c59bdb776ed48e04497f45bad8b2c1337349061`
- Body SHA-256: `75f4dfba6a97e7674200996dfe63c00121c7afb0fba4fbf7aa8846a8bc945926`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=3, candidate_assumptions=9, price=91
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, delta0, little_h
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02236`, `cdm = 0.11722`, `delta0 = -0.00050`, `little_h = 0.6856`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=11, ontology=2]
