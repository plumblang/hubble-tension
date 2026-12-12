# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-879654bccf48fb082a5957fafe4782e829c52156eb2286d18caa4b0f0461cf16`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `53d599d468d4fc8937b54158ff5d80e0b640c011196512bfdb0b04c15638a836`
- Inputs SHA-256: `7cf77590de1f8afae55930769126598498a2b7a49c0f45874aefa44d65776e6c`
- Body SHA-256: `f2d3617aa6c2472ceef6783f2ae6120f48d8dd7f873b542b2a753f50f31bb53b`

## Experiment `h0dn`

Theory `varying_electron_mass`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `mass_ratio`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `varying_electron_mass  declared_domain`
- unprobed `little_h, b, M_B, delay, mass_ratio, cdm`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=11, candidate_assumptions=13, price=24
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
| `tested_domain` | 10 |

Open premises: `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  by consistency_graph  [assumptions=14, ontology=1]
