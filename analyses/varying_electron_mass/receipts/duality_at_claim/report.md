# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-813c65af2497f6dafb114570fa1acedd9553527d7871a2f61f5780f6c6163354`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `32e76d7f0b574944c2091c10c89de5f79e3c57f952d4f0c0c0027a63609bcb87`
- Inputs SHA-256: `b4ed4b177f08f5bb000dfdbef29814db9a91657cb4ce9f3356f14d3d6a9769da`
- Body SHA-256: `5421bd98abba8747837707a2bed58c2a76ddfe0a79ce58426594e7ba4dd2cf49`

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
