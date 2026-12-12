# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-17d0be39aae3f6e414c288c57b30c082bd739fc292177ab3d7de56a23e291f49`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `fbcf6c99fc64ea0c02f3c78c4d59c242c42320a27eff45a8b39e4cd660719956`
- Inputs SHA-256: `41e3088207d0c1fd4439bd84e06de82c556204e8640c0ff3d341a048ac0fb118`
- Body SHA-256: `f30ae6f00d7c2881ba26dc8cf8ebb90395478b1d86663628721a375ae8c8a977`

## Experiment `dovekie_at_claim`

Theory `sign_switching_vacuum_at_claim_dovekie`.
Published fit `sign_switching_vacuum`.
Unfixed coordinates `M_B`, `delay`, `des_offset`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_conflict`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `sign_switching_vacuum_at_claim_dovekie  declared_domain`
- singletons `b = 0.02238001`
- singletons `cdm = 0.1190285`
- singletons `little_h = 0.6882524`
- singletons `mass_coordinate = 0.003143434 eV`
- singletons `zt = 3.447022`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B, delay`
- unused `delay`
- missing premises `regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion.dovekie::dovekie_sn`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=99, dropped_assumptions=8, candidate_assumptions=24, price=110
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=110  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=3  met

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` | `RegimeApproximation` | — |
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
| `tested_domain` | 12 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.thermal_neutrinos`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=2]
