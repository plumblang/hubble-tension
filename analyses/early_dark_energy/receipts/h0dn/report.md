# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-33626e81a52d0eb410fb3bbcbd019c5ceea65bef5c0518e2267c6ef65c53f5cf`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `050f251fc302e91a80417c28782c2103b09b23b0360a42f16efeb61274c9915e`
- Inputs SHA-256: `2483076033da3bc01fea2e7838deb1ad576c15e9a1f2467f30877ce98466c365`
- Body SHA-256: `ff8488bce736e827cae6828b682c3796812708191b32ccbb623d18ce94ee8cae`

## Experiment `h0dn`

Theory `early_dark_energy`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `f_c`, `little_h`, `log_zc`, `theta_i`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `early_dark_energy  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, f_c, log_zc, theta_i`
- unused `theta_i`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=11, candidate_assumptions=12, price=24
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=24  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=3  met

## Open Goals

7 open: broken_premise=3  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | grant `regime.h0dn_flow_cosmography` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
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
| `open_premises` | 4 |
| `tested_domain` | 12 |

Open premises: `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  by consistency_graph  [assumptions=14, ontology=1]
