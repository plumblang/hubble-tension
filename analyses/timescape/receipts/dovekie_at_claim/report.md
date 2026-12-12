# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-87119e91940a3fa7e6d0dc601308f3b8f8e7ff0d5e2dfa335e6cda17d769f5d2`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `bc7bbdbc6d0c5a03f16d7ca4b450f7b83fc342e402c0f884533c6216415ad550`
- Inputs SHA-256: `4645c14472c0a37bcb22a07e66baa2fe94bcc93df30664e29e1776de77b32104`
- Body SHA-256: `1900765cfb45c6cf74fb97cb0b0dfcfac4375e126c3f7150996890e71c0a80b9`

## Experiment `dovekie_at_claim`

Theory `timescape_dovekie`.
Published fit `lane_timescape`.
Unfixed coordinates `M_B`, `des_offset`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `timescape_dovekie  fixed_slice`
- fixed `F = 0.675`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B`
- missing premises `ontology.cold_dark_matter, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion.dovekie::dovekie_sn`
- premises `open=2`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=3, numeric_literals=14, dropped_assumptions=10, candidate_assumptions=5, price=27
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=27  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=3  met

## Open Goals

4 open: broken_premise=2  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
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
| `open_premises` | 2 |
| `tested_domain` | 5 |

Open premises: `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=1]
