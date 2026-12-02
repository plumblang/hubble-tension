# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-eccd65382190fe47d5464d6737aa1b906d317e9b7fab541792424ebe293261b6`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `40af8c332b4a6611605bebb682d7e4acd5fe52e72e4dfac4474c02f71380929d`
- Inputs SHA-256: `f2fc42900bd2824d339d908794f2c4b02d20e369a321e55c058cbf568976fb3b`
- Body SHA-256: `39ab090f7e895f10c2787341fdab58ffe6c71ebf914d132d4a4a88748176195d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=0, candidate_assumptions=1, price=14
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
