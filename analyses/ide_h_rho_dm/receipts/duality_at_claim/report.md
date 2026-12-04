# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-d7b190fdbbbc8ceb37b7fef76821d4537e119b5ab86a1a1f4c55bad81a4792d6`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `37fa4682a7c11297093c0668f05f882fbfac5c7d55395d8bb32216ca7159abc6`
- Inputs SHA-256: `5e5cf9148c50a726de1045e16548316418920f9621b525b542c7aa4e323335d1`
- Body SHA-256: `5901b8ab925b2258e4c904b8cbfd0a79d368802e5bbe728b7647db1f70fdf5ed`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=0, candidate_assumptions=2, price=88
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
