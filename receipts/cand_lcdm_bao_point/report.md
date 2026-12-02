# Plumb Receipt: `ladder/candidates/cand_lcdm_bao_point.plumb`

- Attempt: `attempt-869c1dcc75ec1bd5dade2c1b7c79a4a0a5a4d1b436f169c37a32c1e2158e69a3`
- Target: `ladder/candidates/cand_lcdm_bao_point.plumb`
- IR SHA-256: `4be36ad3f7e296021c6681675e3013c89362137a930187d3f5875bea9396167d`
- Inputs SHA-256: `d792f69f9cb7936e9290b45fbef39588057a8e20cb83c4ebd36553697ee1a10f`
- Body SHA-256: `52718984c8c591d553faca9accf9179486a20dc1de07e6956520938b612769b7`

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
  - hubble.t1_bao_ladder_audit::ratios BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant; candidate `reference_background.background_bao` asserts it, but candidate grants carry no authority under audit  [assumptions=14, ontology=1]
