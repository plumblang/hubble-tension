# Plumb Receipt: `ladder/candidates/cand_lcdm_bao_point.plumb`

- Attempt: `attempt-d376202f3c24`
- Target: `ladder/candidates/cand_lcdm_bao_point.plumb`
- IR SHA-256: `d376202f3c245631419eb1e208ffaf6eac700eb50c87813383e1d2aad9e6628a`
- Inputs SHA-256: `1bd79b8425ef6b47f4253dbeff3e0d929ed7ffe93228525be1c39a9f312ddb57`
- Body SHA-256: `84994b362ec0da0f738af3a4e706c3a2e6b2231a8653c47bfb318263c73d142b`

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
