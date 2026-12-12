# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-a019883a23e774ed990353ab4e0a3c63c3bfaa20728050ffad077bad7d61bd18`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `5cdd93dca803796c90be6e728325d0640f489b0b97325e984858b04a0d896f1f`
- Inputs SHA-256: `f0f590fada9d7a8dbcdf0d87facb6b630a7e9efa1e5a332580085234ae0d7676`
- Body SHA-256: `af0a1fb42acbc8955e3c16d6b8165bae08883956cbd1741946c484bb28dd641a`

## Experiment `duality`

Theory `varying_electron_mass`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `mass_ratio`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `varying_electron_mass  declared_domain`
- unprobed `little_h, b, M_B, delay, mass_ratio, cdm`
- unused `cdm, mass_ratio`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=2, candidate_assumptions=13, price=15
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=15  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=3  met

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
