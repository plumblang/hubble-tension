# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-2aca41dc40dffa9585766c71d8ff99e024cc14aaac63ec7921e035fc73a12d84`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `c9050f4913c8b2ca32a1392094030578a2cbc7c6803a319b9e06808e0107d3b9`
- Inputs SHA-256: `dd63e6a51ec6d9a4eac722542d2162320d84a3b261bf7a6a49b83b35c9e6617e`
- Body SHA-256: `4429310557a75c47d0fcceb18a2053296a9a013bf38bef1f84c69c4fbf205147`

## Experiment `h0dn`

Theory `self_interacting_dark_radiation`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `fluid_neff`, `little_h`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `self_interacting_dark_radiation  declared_domain`
- unprobed `little_h, b, M_B, delay, fluid_neff, cdm`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=7, dropped_assumptions=11, candidate_assumptions=14, price=21
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=21  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=3  met

## Open Goals

8 open: broken_premise=3  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | grant `regime.h0dn_flow_cosmography` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.late_geometry` | `RegimeApproximation` | — |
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
| `open_premises` | 5 |
| `tested_domain` | 10 |

Open premises: `regime.cand.endpoint_proxy`, `regime.cand.late_geometry`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  by consistency_graph  [assumptions=14, ontology=1]
