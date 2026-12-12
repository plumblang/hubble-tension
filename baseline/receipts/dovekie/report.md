# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-7d955f8d7cbdcf412d69dfbbc41ebe2e1d1bfedf11c7679460bef90e89b7bbc3`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `a68699ce9cf862644bbfe585561f717ef4a68bae0d026684372b2bc30f36417a`
- Inputs SHA-256: `af5e850c36cb434c2af9d53427eba60b3ae818788c5207a67433029b500ff4f1`
- Body SHA-256: `fb866d43006354669435af39e3104b865ab7e25d513e167f7bd5afead5824028`

## Experiment `dovekie`

Theory `baseline_lcdm_dovekie`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `des_offset`, `little_h`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `baseline_lcdm_dovekie  declared_domain`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `des_offset in [-1 mag, 1 mag]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `M_B, delay`
- missing premises `regime.r22_kinematic_q0j0`
- premises `open=7`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=1, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=8, price=3
- Study admission `within_limits`
  - std.cosmology.expansion.dovekie  price <= 12  actual=3  met
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=1  met

## Open Goals

8 open: broken_premise=1  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | grant `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 12 |
| `open_premises` | 7 |
| `tested_domain` | 11 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.hyrec_camb_epochs`, `regime.r22_kinematic_q0j0`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=64693528673579362409683986556064236777/2658455991569831745807614120560689152 dimensionless (~24.335001))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7280231092508345/281474976710656, 3640115546254233/140737488355328] (~[25.864577, 25.864577]))  by consistency_graph  [assumptions=6, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[692077115158726308453/18446744073709551616, 346038557579367053619/9223372036854775808] (~[37.517576, 37.517576]))  by consistency_graph  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=0]
