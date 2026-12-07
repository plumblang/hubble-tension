# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-edf7affb431a7b7b2eeb8d8d0e4f1640ae48b0f66a790c02117950bda319437f`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `1209c9444ab383b858035624c1d120dad6932027b197767c7924c6d2deba7a85`
- Inputs SHA-256: `478f9df82b34cc755201bc527f984d9289d26b8e4128c5460835297f75eb3668`
- Body SHA-256: `2ece64a807cdfc35696f90f109b59cdd6c5e26c5d26731f583625d8e80219722`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=0

## Open Goals

3 open: unproved_assumption=3

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.s8_reduction` |  | `regime.s8_reduction` (regime_approximation) is not discharged: Published flat LCDM S8 reduction with GR Weyl potential and survey nonlinear response |
| `unproved_assumption` | `regime.shapefit_response` |  | `regime.shapefit_response` (regime_approximation) is not discharged: T0 reference-shape screen: fiducial sound rescaling, cold+baryon normalisation and zero shape correction in DESI Eq. 4.10 |
| `unproved_assumption` | `regime.velocity_index` |  | `regime.velocity_index` (regime_approximation) is not discharged: Scale-independent linear growing mode and standard velocity-density continuity |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

- Assumptions: 0 discharged, 0 postulates, 1 calibration floor, 3 burn-down targets, 9 tested domain

## Findings

  - std.cosmology.growth::global_joint COMPARED(chi2.hi=403787561138589470794118327780757786605/170141183460469231731687303715884105728 dimensionless (~2.37325))  [assumptions=13, ontology=0]
  - std.cosmology.growth::growth_desi COMPARED(chi2.hi=2047383357520010876098925015692123536703125/3823412674723664575474477089103347623919616 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - std.cosmology.growth::shear_s8   COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
