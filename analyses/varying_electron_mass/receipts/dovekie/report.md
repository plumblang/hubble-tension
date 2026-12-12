# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-05716a77bfb0f68313ad3be24ff4714404aa50568bae818a503fc9175e636e92`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `6fee58a917616288a806c55a8a185c736fc3c3954fb1bf880fbdd5811dc7f3cb`
- Inputs SHA-256: `c76134b9b17e449fa1c49c55f17c134ce02298e40d2a7033c15abe0e78ea9c2f`
- Body SHA-256: `7d56d76a8eca5e572a73f31299aa40487d2b9627663f744b2002214e8b6a03c7`

## Experiment `dovekie`

Theory `varying_electron_mass_dovekie`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `des_offset`, `little_h`, `mass_ratio`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `varying_electron_mass_dovekie  declared_domain`
- profiled `b in [0.01, 0.034]`
- profiled `cdm in [0.04, 0.2]`
- profiled `des_offset in [-1 mag, 1 mag]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `M_B, delay, mass_ratio`
- missing premises `regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=14, price=20
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=20  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=4  met

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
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
| `open_premises` | 4 |
| `tested_domain` | 9 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6542332078357831/281474976710656, 817791509794743/35184372088832] (~[23.243033, 23.243033]))  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=1]
