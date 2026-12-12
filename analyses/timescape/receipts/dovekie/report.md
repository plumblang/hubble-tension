# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-5464e143e55a3b564c9c42d27f6e6169c0669ac19c484b4eb3981c14de427d26`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `090f5ab5dfb84ef11cba552fcee9be40bf2915e0b20df0dc23fb2dea78bf7a4b`
- Inputs SHA-256: `4e9c24df0802884329816f846f96aa254f1a238f0168e9fbb41b2ba49a0016d3`
- Body SHA-256: `f1a6adf54c7e9086ee65b660b4c2977deb431f339a7d6b082250f9da62eae0dd`

## Experiment `dovekie`

Theory `timescape_dovekie`.
Unfixed coordinates `F`, `M_B`, `des_offset`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `timescape_dovekie  declared_domain`
- profiled `F in [0.5, 0.799]`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B`
- missing premises `ontology.cold_dark_matter, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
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
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 11 |
| `open_premises` | 2 |
| `tested_domain` | 3 |

Open premises: `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7593936580811419/281474976710656, 1898484145285841/70368744177664] (~[26.979082, 26.979082]))  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=1]
