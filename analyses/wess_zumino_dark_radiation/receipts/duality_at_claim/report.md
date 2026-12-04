# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-8a610cb2c5997ba6fcec4deb73eb3db78d7360178cca68386bee60dfacc7571f`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `1c6da5ee7398155044cf64935c8690d143af0a5181244adb1b19d2e4b0075dad`
- Inputs SHA-256: `2a114cf18021c434b9f5b563240bf6b48fb8e8eba5c301550d654d9450f11219`
- Body SHA-256: `ccf19ff85b27d5402ab9c6d0d80bbb6a05823ec4adb13c0df826e02edee4918b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=23, dropped_assumptions=0, candidate_assumptions=2, price=25
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.022718`, `bc = 0.151518`, `little_h = 0.714`, `log_zt = 4.27`, `n_ir = 0.59`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=12, ontology=3]
