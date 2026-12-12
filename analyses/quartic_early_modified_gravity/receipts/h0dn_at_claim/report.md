# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-8237abe7797a367e9a5b3c00c6eca9a27fafddc9db83bb13158b119d431718d9`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `440321fe3106946dd4598ac5bc3b7c8a21c204de18c7fc1f41d1c86fce7b0567`
- Inputs SHA-256: `46942eb6ccd8d3b458892018934ddf6a4da443dfb5ba87df7746fa215da0552c`
- Body SHA-256: `74560c5a351ba37099cd6c49b1f6fe3654c26e2bb3792ae2ae719ca97cf9e545`

## Experiment `h0dn_at_claim`

Theory `quartic_early_modified_gravity_at_claim`.
Published fit `world_cup_emg_a`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `quartic_early_modified_gravity_at_claim  declared_domain`
- singletons `b = 0.02249288`
- singletons `cdm = 0.1221721`
- singletons `initial_coupling = 0.01403294`
- singletons `initial_field = 0.3522756`
- singletons `little_h = 0.6963271`
- singletons `log_potential_scale = 2.530718`
- singletons `neutrino_mass = 0.001031264 eV`
- unprobed `M_B, delay`
- unused `delay`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial`
- premises `open=6`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=27, dropped_assumptions=14, candidate_assumptions=16, price=43
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=43  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=2  met

## Open Goals

9 open: broken_premise=3  unproved_assumption=6

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | grant `regime.h0dn_flow_cosmography` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.classig_output` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.emg_distance` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.emg_stars` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 12 |
| `open_premises` | 6 |
| `tested_domain` | 5 |

Open premises: `regime.cand.classig_output`, `regime.cand.emg_distance`, `regime.cand.emg_stars`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  by consistency_graph  [assumptions=15, ontology=1]
