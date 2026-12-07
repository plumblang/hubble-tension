# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-6f3945f57e31a0702671c7504b4893451e2e4e3e29749a6a65752746611a6239`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `d059938d9cea91cbd2a40e071f35f13cc9a8881312c3ce6b1510c2f5b51b3b03`
- Inputs SHA-256: `98607c3aab2dd728b9d609811a89f1cd4523444cc6b9fb98fffe9c8896785007`
- Body SHA-256: `b8b3e972619500dd3b75048fb5e2235fbdfee36a575ff2d9ecfa08e7db225314`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=4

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
