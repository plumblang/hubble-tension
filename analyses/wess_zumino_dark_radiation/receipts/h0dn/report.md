# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-b72151d536317e960f8933d73e55da87ec7dec75bf67cf54368ad8bd81a0e4f3`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `a4d6250ec066394dceae44df0a1ed0d553ec35c54ab91bde5ac3de978cc6a7e5`
- Inputs SHA-256: `818cf213ccb0b16b33645a806e5416ad0f39118feabc3e8267cca0bdcf446127`
- Body SHA-256: `9f93eca0d453c310438b1b3b19c5abc58b20d647eab249105ed5a7c88abe47ee`

## Experiment `h0dn`

Theory `wess_zumino_dark_radiation`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `log_zt`, `n_ir`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `wess_zumino_dark_radiation  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, n_ir, log_zt`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=23, dropped_assumptions=11, candidate_assumptions=15, price=37
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=37  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=3  met

## Open Goals

8 open: broken_premise=3  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | grant `regime.h0dn_flow_cosmography` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.wz_acoustic` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.wz_late` | `RegimeApproximation` | — |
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
| `postulates` | 4 |
| `empirical_floor` | 12 |
| `open_premises` | 5 |
| `tested_domain` | 12 |

Open premises: `regime.cand.wz_acoustic`, `regime.cand.wz_late`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=3]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  by consistency_graph  [assumptions=15, ontology=2]
