# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-6587d4ea532804efc9c7d823caa05338b9006402804268f3353627da2d5a1810`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `3cc985836892a363958745df45a5e49c347f58a21903e721fd27e010751877a2`
- Inputs SHA-256: `d049ff40db7267d6b03395274b6be2cf9ea3b198919dcdd759bb80e7867c80e8`
- Body SHA-256: `cf42f020454479d154be4a459ad25b1f82e792002f22b68fb3ba5d505a8041ec`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=4, price=20
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=6, ontology=2]
