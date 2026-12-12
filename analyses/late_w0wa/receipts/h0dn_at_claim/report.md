# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-07c61cb3b3a057351583928fb1bda3d547b6f1d565df4f8a741111d70a839e17`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `e50a1048c74c1842f768f6310be3790171b40fec1be410e4b759df370eec71ae`
- Inputs SHA-256: `5d9beffc0270c488ff0d3dd47fe0069489fd9b7d88e1edb2269953ce7c4f5146`
- Body SHA-256: `c5977fee296d8f2c8eb0efbf3b9f6ec13eb2ff6585a7f1349b2c549107293ac8`

## Experiment `h0dn_at_claim`

Theory `late_w0wa_at_claim`.
Published fit `desi_cpl`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_w0wa_at_claim  declared_domain`
- singletons `b = 0.02223616255`
- singletons `bc = 0.14127932985`
- singletons `little_h = 0.6751241299`
- singletons `w0 = -0.841069645`
- singletons `wa = -0.6038280614`
- unprobed `M_B, delay`
- unused `delay`
- missing premises `regime.h0dn_flow_cosmography`
- premises `open=8`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=17, dropped_assumptions=5, candidate_assumptions=23, price=24
- Study admission `rejected`
  - std.cosmology.expansion.h0dn  price <= 12  actual=24  exceeded
  - std.cosmology.expansion.h0dn  free_parameters <= 4  actual=2  met

## Open Goals

9 open: broken_premise=1  unproved_assumption=8

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | grant `regime.h0dn_flow_cosmography` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `numerical` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `regime` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `regime` | — |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` | `regime` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `regime` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `regime` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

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
| `postulates` | 3 |
| `empirical_floor` | 15 |
| `open_premises` | 8 |
| `tested_domain` | 17 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.hyrec_camb_epochs`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=216505089372880937923968105233101717593/21267647932558653966460912964485513216 dimensionless (~10.18002))  by consistency_graph  [assumptions=18, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2.hi=1580370296771840915927074887912119758843/2722258935367507707706996859454145691648 dimensionless (~0.580536))  by consistency_graph  [assumptions=18, ontology=3]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=228851732316410945079648377794915153209/21267647932558653966460912964485513216 dimensionless (~10.760557))  by consistency_graph  [assumptions=30, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  by consistency_graph  [assumptions=17, ontology=2]
