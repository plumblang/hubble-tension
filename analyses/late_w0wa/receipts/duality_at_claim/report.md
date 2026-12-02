# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-0bdeb0f88c01ccc07ddb32e49b6bcf926aecc57e3e49b792e4d0c3d996208346`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `78c5578fce1c68f3cc364c000c6857bbb04a898c45c64404c82a02ed2d3136be`
- Inputs SHA-256: `f0fee1e2e5347c9e53c3061442fdc2f8ab4201e2c005ca2ea7c461f41b7e5753`
- Body SHA-256: `d7393456326c59af6e63e0748c52be4d3204f9e9487256b78dbd204cd771bef0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=13, dropped_assumptions=0, candidate_assumptions=1, price=13
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
