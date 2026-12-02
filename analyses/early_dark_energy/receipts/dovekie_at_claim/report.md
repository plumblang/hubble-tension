# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-ff0f3efe9545596585a3fc41cd9618ba1fd8ed009569808cf1b5f4ee57b6fd78`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `7898d6fc936a32af305f2c880f03de8e0b13d7f4febfc6c99d5ae43cbf382c78`
- Inputs SHA-256: `91ae310b68ad19c555ec8cb73b66b2a44c21c7aca0f17042c18d635cd174269e`
- Body SHA-256: `41a4ad037f4fb9c1ed35f6fe3a0815d646069dec734ffca2c998d903f6a80a27`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=14, dropped_assumptions=6, candidate_assumptions=5, price=21
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 1 |
| `unresolved` | 2 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 67 boxes (search limit 64)  [assumptions=7, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=19, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
