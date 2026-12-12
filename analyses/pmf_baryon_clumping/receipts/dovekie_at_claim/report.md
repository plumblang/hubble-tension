# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-a53e1bc4a9ff175611a4083f555bff64213b68fecf186d6dedcf2eb695b4d90e`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `3afa4ff93db0edb7d2b2bed90e47e0b1645950d399d80cb0a71afab9d8534486`
- Inputs SHA-256: `19edf5d75bb5b30779ad77cfe7a71346b1d49c6d4a2fdd919c2e4851dd9ef65f`
- Body SHA-256: `30b9367a0a505c23cc45bb404fe0e756afd3e0b3ce5c60dfd6fedfde198bc5ce`

## Experiment `dovekie_at_claim`

Theory `pmf_baryon_clumping_dovekie`.
Published fit `jedamzik_pmf_shoes_medians`.
Unfixed coordinates `M_B`, `delay`, `des_offset`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_baryon_clumping_dovekie  fixed_slice`
- fixed `b = 0.02279`
- fixed `bc = 0.14199`
- fixed `little_h = 0.6993`
- fixed `pmf = 9.6e-16 T`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B, delay`
- missing premises `regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion.dovekie::dovekie_sn`
- premises `open=4`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=2, numeric_literals=31, dropped_assumptions=6, candidate_assumptions=10, price=39
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=39  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=2  met

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.mhd_endpoints` | `RegimeApproximation` | — |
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

Open premises: `numeric.gl8_quadrature`, `regime.cand.mhd_endpoints`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=15, ontology=1]
