# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-413dea39cd57c220f5e0b5ceb323bbc79f68a7d591603ab515ff5a6b6e69f208`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `d8dd39e2271437815f9d166adad461bcc1a76efd0d0a2d075ef302cd01f0e348`
- Inputs SHA-256: `963ef9fed55ea6f23fdbb8236ca65c210f37550464c44cb747a0949ea8687ed9`
- Body SHA-256: `bbaf5aead586a68dfad73365e87f8b268ab03758f5c8a265a7651d620d3d3953`

## Experiment `dovekie_at_claim`

Theory `ide_h_rho_dm_dovekie`.
Unfixed coordinates `M_B`, `delay`, `des_offset`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `ide_h_rho_dm_dovekie  fixed_slice`
- fixed `b = 0.02236`
- fixed `cdm = 0.11722`
- fixed `delta0 = -0.0005`
- fixed `little_h = 0.6856`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B, delay`
- unused `delay`
- missing premises `calibration.shoes_2022_baseline, ontology.cold_dark_matter, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion.dovekie::dovekie_sn`
- premises `open=4`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=7, numeric_literals=82, dropped_assumptions=10, candidate_assumptions=10, price=99
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=99  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=7  exceeded

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.ide_late_dust` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 11 |
| `open_premises` | 4 |
| `tested_domain` | 14 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.ide_late_dust`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  by consistency_graph  [assumptions=16, ontology=1]
