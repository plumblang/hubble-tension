# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-df453fb2915b59d65ab811d356dc03eea6f94574fca6e371bbfddc057b2a3938`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `c9513800e1f585c27138d5f28ee4feca18f9593b337c6d70d541e92fdb7cc89b`
- Inputs SHA-256: `73b5eecb14524700d29e21f2dd1842398d4a8387dfa20f9de85bcc9e9e9fb4c0`
- Body SHA-256: `fb00eacb1b21f458da4c2c522837be5014034a8485acf95f5d9bc04e4aac9415`

## Experiment `duality`

Theory `late_g_transition`.
Unfixed coordinates `M_B`, `little_h`, `om`, `prior_g`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_g_transition  declared_domain`
- unprobed `little_h, om, prior_g, M_B`
- unused `M_B, little_h, om, prior_g`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=4, price=9
- Study admission `within_limits`
  - std.cosmology.duality  price <= 12  actual=9  met
  - std.cosmology.duality  free_parameters <= 4  actual=4  met

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` | `RegimeApproximation` | — |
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
| `open_premises` | 3 |
| `tested_domain` | 0 |

Open premises: `regime.cand.chandrasekhar_luminosity`, `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=2]
