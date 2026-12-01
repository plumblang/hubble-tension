# Plumb Receipt: `ladder/candidates/cand_lcdm_bao_point.plumb`

- Attempt: `attempt-41703b0843a969ec9bcff8dad05801c272c67f121368b6d3445db8e1cd8f887f`
- Target: `ladder/candidates/cand_lcdm_bao_point.plumb`
- IR SHA-256: `3c3c77894e29df33e652adb784716d54f0e802e8952dfc6227eca5f5cf77d4b6`
- Inputs SHA-256: `24acc812ee9275bb8aa5b63a1dfeddc0c3e19da8a025252da0933d7f8a6bbced`
- Body SHA-256: `fb838b33def65fb8253e7262f0dbd44dda534eea0a93c0ca491de1c28ad38f93`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=2, price=5

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 1 |
| `unassessed` | 2 |

## Findings

  - calibrated_shape                 UNASSESSED(NoCatalogueEntry): Calibration-disjoint binned supernova likelihood  [assumptions=0, ontology=0]
  - desi_dr3                         UNASSESSED(NoCatalogueEntry): DESI DR3 BAO holdout  [assumptions=0, ontology=0]
  - hubble.t1_bao_ladder_audit::ratios BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `late_w0wa_only` asserts it, but candidate grants carry no authority under audit  [assumptions=14, ontology=1]
