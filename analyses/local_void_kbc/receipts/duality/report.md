# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-3bd7dfd04322009802f349edefba1471185c44a12a6aa084aa1c6ae7d476b5d3`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `adc454fcfaea8a5bd446edc2f540e0d7fde1e573b9071911b5ce31840c977723`
- Inputs SHA-256: `162164e75005d5970ac1c2cfc7d1c13e1d2296d607d99c9e20ea126e051e7a73`
- Body SHA-256: `f2b9ce0f706060f15129e32d41afe10dc031bc418117d825a37e125c312f33b6`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
