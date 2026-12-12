# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-d1c12dba96a9a8f076f1a877f3baf1aef8611da4528ca7da9d73b0444f518f5a`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `bcf6e44782e2d28301ad51f53ad3ab0b07009ca815aeb630a290aa7d79494b37`
- Inputs SHA-256: `54f59c8ccdec8acae7e9fb8fea27e79688288648f2bd6c640cd805c2580bf3c0`
- Body SHA-256: `6b393e27cee1624ffdbdaf8b8ab4f5ff09755cd604b7f4bde8599d6c6d071679`

## Experiment `duality`

Theory `extra_radiation`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `neff`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `extra_radiation  declared_domain`
- unprobed `little_h, b, M_B, delay, neff, cdm`
- unused `cdm, neff`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=5, dropped_assumptions=2, candidate_assumptions=13, price=11
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=11  met
  - std.cosmology.duality  free_parameters <= 4  actual=4  met

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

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
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
