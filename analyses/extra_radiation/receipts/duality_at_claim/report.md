# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-d5f7b616ec40ae3b95e5e8bad1dd35ae8a27e78549a77f0a33da0f1c682e9942`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `fdd5c4b6177d894994f1bc75f282cc04312aa25a74b497dd766d73ed2a70369c`
- Inputs SHA-256: `df719ca977b922bd1d0d646c7d1dcfb2677928cca43eabeb4ee7b3dda8fb1e53`
- Body SHA-256: `cd6c94703f7916b1649f7d8362b4b9e08aacb8761d16eaceb4bd187c936b603c`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=5, dropped_assumptions=2, candidate_assumptions=13, price=11
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02235638308`, `cdm = 0.1146573917`, `little_h = 0.6686827166`, `neff = 2.833508707`

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 4 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
