# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-069e0d5705d8c0b0eaca18aef211dcd8ed236d825840debd5ffe5e6a9827473b`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `0c6b77280469207ea5b002c363e81b3eeec574089341ce0eaea04c8ff46bbab4`
- Inputs SHA-256: `cc7551fadcafc2978c8800d6ccff913fc7c89c1fd10cbc1cdb0a9a7dde27e5ae`
- Body SHA-256: `24c1f89a6d1632ca6049a2548fe1ac69d2c4252a88e937383a7a17ef555c8500`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=4, candidate_assumptions=23, price=23
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.h0dn_flow_cosmography

## Open Goals

9 open: broken_premise=1  unproved_assumption=8

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | grant `regime.h0dn_flow_cosmography` through a reviewed prediction or rule for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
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
| `postulates` | 3 |
| `empirical_floor` | 15 |
| `open_premises` | 8 |
| `tested_domain` | 17 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.h0dn_flow_cosmography`, `regime.hyrec_camb_epochs`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=216505089372880937923968105233101717593/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=18, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2.hi=1580370296771840915927074887912119758843/2722258935367507707706996859454145691648 dimensionless (~0.580536))  [assumptions=18, ontology=3]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=228851732316410945079648377794915153209/21267647932558653966460912964485513216 dimensionless (~10.760557))  [assumptions=30, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=17, ontology=2]
