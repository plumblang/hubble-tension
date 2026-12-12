# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-8ec50a466a93377e2a805eb606acb5f48a740ee98b19fb5644418ee2da42c406`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `f55a0de67e3e73c195451ab7ad239a6d87be9fb84a3c6f6c5c81b1b851d1d848`
- Inputs SHA-256: `b9a6ebe4401bfe3da4de8e37178d91ca93e8527d73d7f960e843c4d90ec12f26`
- Body SHA-256: `6e5ef68f86ad8d75f3b3653233aa3c893e2f85c92a10fdc7ce53525769d0cf7a`

## Experiment `duality_at_claim`

Theory `ide_h_rho_dm`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `ide_h_rho_dm  fixed_slice`
- fixed `b = 0.02236`
- fixed `cdm = 0.11722`
- fixed `delta0 = -0.0005`
- fixed `little_h = 0.6856`
- unprobed `M_B, delay`
- unused `M_B, b, cdm, delay, delta0, little_h`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=6, numeric_literals=82, dropped_assumptions=3, candidate_assumptions=9, price=91
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=91  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=6  exceeded

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.cand.ide_late_dust` | `RegimeApproximation` | — |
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
| `tested_domain` | 4 |

Open premises: `regime.cand.ide_late_dust`, `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
