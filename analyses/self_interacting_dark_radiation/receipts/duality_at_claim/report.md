# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-8f3f3b0b224086abbdf2468b996d285fdd32f2f29cdab291726d4ce0d8eeb005`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `158d8be4ee8c279fc8158be4aad2f329d0d961d6913ed48ef68b34843bf87523`
- Inputs SHA-256: `31b6d072a5cb45304ebbd7bc2d84958d4dd54d472ccc1093d96a97d02d4921e0`
- Body SHA-256: `c6a8853f80a4140d059249ef62c98208e10a657e2de88d8aeae1d067d568256a`

## Experiment `duality_at_claim`

Theory `self_interacting_dark_radiation`.
Published fit `act_sidr`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `self_interacting_dark_radiation  fixed_slice`
- fixed `b = 0.02259426168`
- fixed `cdm = 0.1181630366`
- fixed `fluid_neff = 0.02281103436`
- fixed `little_h = 0.684357927`
- unprobed `M_B, delay`
- unused `cdm, fluid_neff`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=3, numeric_literals=7, dropped_assumptions=2, candidate_assumptions=14, price=12
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=12  met
  - std.cosmology.duality  free_parameters <= 4  actual=3  met

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 4 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
