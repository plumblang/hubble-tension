# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-0f154c92428c803b3db8ef3583d6ba2429780e0c95279d1b717a29fa27be3fa0`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `3838f797c5a645328881834157ae59e1227d72bd7a019b9555121fe0841bd190`
- Inputs SHA-256: `07ef6e234a655651f033ab3c699a239e6a2d7787cbdeb25fcc73080353b38adb`
- Body SHA-256: `d7cadf9cb96199d327a06177c2358b4946808b9fd146901073ac51f28633ab04`

## Experiment `h0dn_at_claim`

Theory `sign_switching_vacuum_at_claim`.
Published fit `sign_switching_vacuum`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `sign_switching_vacuum_at_claim  declared_domain`
- singletons `b = 0.02238001`
- singletons `cdm = 0.1190285`
- singletons `little_h = 0.6882524`
- singletons `mass_coordinate = 0.003143434 eV`
- singletons `zt = 3.447022`
- unprobed `M_B, delay`
- unused `delay`
- missing premises `regime.h0dn_flow_cosmography, regime.template_near_fiducial`
- premises `open=9`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=99, dropped_assumptions=6, candidate_assumptions=23, price=107
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=107  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=2  met

## Open Goals

11 open: broken_premise=2  unproved_assumption=9

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | grant `regime.h0dn_flow_cosmography` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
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
| `postulates` | 3 |
| `empirical_floor` | 13 |
| `open_premises` | 9 |
| `tested_domain` | 12 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.cand.thermal_neutrinos`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.hyrec_camb_epochs`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2.hi=5762520008528586042656638026529808772787/2722258935367507707706996859454145691648 dimensionless (~2.116816))  by consistency_graph  [assumptions=17, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  by consistency_graph  [assumptions=16, ontology=2]
