# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-c5716430c93ef2e1028ace7a72445b58dc6d66f5d9f1bfebbccd1e1d272cb57a`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `d6d48a7c7ec6d69bb092dd2145bf8e77976889a6192b321473b960e2ee55c997`
- Inputs SHA-256: `a68a7cb56aa4ec247c4902be9766d8bcf0b1ee03cd58171390471d977b2de90a`
- Body SHA-256: `64e0e9582345606740507a9994bbc89847aaaf351d889e1b15e0fd512882715f`

## Experiment `dovekie_at_claim`

Theory `pmf_phenomenological_clumping_dovekie`.
Unfixed coordinates `M_B`, `delay`, `des_offset`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_phenomenological_clumping_dovekie  fixed_slice`
- fixed `b = 0.0227`
- fixed `cdm = 0.1216`
- fixed `clumping = 0.61`
- fixed `little_h = 0.7103`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B, delay`
- unused `clumping, delay`
- missing premises `calibration.shoes_2022_baseline, ontology.cold_dark_matter, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion.dovekie::dovekie_sn`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=7, numeric_literals=11, dropped_assumptions=10, candidate_assumptions=12, price=28
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=28  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=7  exceeded

## Open Goals

5 open: broken_premise=2  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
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
| `open_premises` | 3 |
| `tested_domain` | 14 |

Open premises: `numeric.gl8_quadrature`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  by consistency_graph  [assumptions=15, ontology=1]
