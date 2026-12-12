# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-9215301c7b0c32164b26d02ece370e240648d282377f29aec5d76e468c9893fa`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `638d817a9f30c3fd92a29c88c9eb4f0838a429ab165deb8d2c5fff91321b7b60`
- Inputs SHA-256: `5ce746f57bfcd61fe9913b5ec9dec7da116f5d0aa42eb50455f9a2e3551b9989`
- Body SHA-256: `80f4ad765069e9988f8fec78fc9ae27ca8762a8612ae73e74bad85ba902b042d`

## Experiment `duality`

Theory `cold_nede`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `f_nede`, `little_h`, `log_mass`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `cold_nede  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, f_nede, log_mass`
- unused `f_nede, log_mass`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=15, dropped_assumptions=2, candidate_assumptions=13, price=20
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=20  exceeded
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
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
