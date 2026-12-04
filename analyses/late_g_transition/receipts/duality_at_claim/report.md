# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-da02c7ee751768f49dd2669fc9477a5a714dbe411708f0d8ce9a30ccec75c881`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `061a7cdf8e158c2c6c957626ce15e0055e419adcecdf9ec009fe883fde9d15b0`
- Inputs SHA-256: `594db4ff694d4142bcacc18375059f592b56665961b84128f2a5df1fb514021c`
- Body SHA-256: `0fb4bcb0ea6ba775b59eac49cfa503988065ead86c02888d954fa4a40f774fa1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=2, price=6
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
