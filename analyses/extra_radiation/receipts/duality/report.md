# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-a886c07ce32ad1573a78112fd3b937acf52cd9ec61a7840140f678b3dcf64b86`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `f6caa83c714c8cbb489f3e5f23eabd6cc83f1778add02e476c8e91c36611bc2e`
- Inputs SHA-256: `ce182d26b6d4034ed9e33645bd77b0b607decd0180d06bf6069dfddfe5e9741b`
- Body SHA-256: `2e7f5191d37ffaa3ac1989fa428e0735c46ef9ffb3f68c508a6c11e0511ccf6c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=1, price=7
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
