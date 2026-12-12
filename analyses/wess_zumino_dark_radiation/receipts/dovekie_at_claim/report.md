# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-03d5769e99a5de2a185d0461a2cf591ce983cfc7c7d755c665e9999925b8476b`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `0fb37bf0989aa7d93b3d415b6a2950b7915b36feded3bfdf19dce6b408634d35`
- Inputs SHA-256: `052e0291d77ee8c7d63ecf2a9f8b8dd9d6ea36609b7c913e01d0e72f2a7895e1`
- Body SHA-256: `32f95b1fb543c4f81d7a846496815002f5798d803c6f945cf40069821a9d30d1`

## Experiment `dovekie_at_claim`

Theory `wess_zumino_dark_radiation_dovekie`.
Published fit `aloni_wzdr_d_plus`.
Unfixed coordinates `M_B`, `delay`, `des_offset`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `wess_zumino_dark_radiation_dovekie  fixed_slice`
- fixed `b = 0.022718`
- fixed `bc = 0.151518`
- fixed `little_h = 0.714`
- fixed `log_zt = 4.27`
- fixed `n_ir = 0.59`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B, delay`
- missing premises `regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion.dovekie::dovekie_sn`
- premises `open=5`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=23, dropped_assumptions=6, candidate_assumptions=16, price=33
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=33  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=4  met

## Open Goals

7 open: broken_premise=2  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `numerical` | — |
| `unproved_assumption` | `regime.cand.wz_acoustic` | `regime` | — |
| `unproved_assumption` | `regime.cand.wz_late` | `regime` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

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
| `postulates` | 3 |
| `empirical_floor` | 11 |
| `open_premises` | 5 |
| `tested_domain` | 17 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.wz_acoustic`, `regime.cand.wz_late`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=3]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=17, ontology=2]
