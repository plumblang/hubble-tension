# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-7605072702bd18ae0ab294f0b9e9f098639d0dc4e81e4feb38187ffe9aaab0bf`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `2cbe9f8c4d33c84870174eef53ad907988687baa0c10517d647757724fd6595b`
- Inputs SHA-256: `3bdf8f3ef53ac19286c0f6ded3bc101a4f784550506f205a4695069e1d35ccdb`
- Body SHA-256: `d0c7af4c41ce2651f21e3963a6fbe7ae8436290c0e95ff1508e0c7d5535bb867`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=5, candidate_assumptions=1, price=25
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.bbn::deuterium     BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.bbn::helium        BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
