# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-cf0d0669ea7972fca8e90124a35481afba0e9ac10faede0f7ff0389bae45e4c7`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `d5b2649e88236ab400a7c873b9388cb99b7cfe94f812a3e46c8acf88ec28b161`
- Inputs SHA-256: `f006c47ee29126d8e6ac6a33b18c858cde5ff9d593963c94b51a8c710269546e`
- Body SHA-256: `075952f746fdb57bfdac2878e05bdc3a115960daa0f887bd33679443308610f5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=9, ontology=2]
