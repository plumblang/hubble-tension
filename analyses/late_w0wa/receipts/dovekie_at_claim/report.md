# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-093a547264c992dd4714ae7f37aa4b20193bdd5f4845c43f00bb2ec97e524835`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5d46f8f4a5d6c2f6ab8218656ed89b58bfd426ab3749781b60aefc295b7f37a7`
- Inputs SHA-256: `c9839ed59422d8460184901d61f608f02b3f3e5cc3d3ac10666c37a63d75c8e9`
- Body SHA-256: `215b5d64ffddbf959bf3f8e029baddaa880f079d2ce3269ed8ed5032d8241032`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=2, candidate_assumptions=24, price=22
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Open Goals

8 open: broken_premise=1  unproved_assumption=7

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | supply a reviewed bridge granting `regime.r22_kinematic_q0j0` for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.blackbody_photon_gas` |  | `regime.blackbody_photon_gas` (regime_approximation) is not discharged: The CMB monopole is a Planck spectrum, so its energy density is a_rad * T^4. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.hyrec_camb_epochs` |  | `regime.hyrec_camb_epochs` (regime_approximation) is not discharged: Standard drag and optical-depth epochs from local HyRec-2 fits with CAMB convention offsets |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` |  | `regime.r22_kinematic_q0j0` (regime_approximation) is not discharged: Adopt the R22 flow reduction at q0=-0.55 and j0=1. The full-fit magnitude marginal retains a response to redshift-dependent changes in the flow rows. |
| `unproved_assumption` | `regime.radiation_matter_drag` |  | `regime.radiation_matter_drag` (regime_approximation) is not discharged: Relativistic neutrinos and negligible early dark energy |
| `unproved_assumption` | `regime.single_momentum_neutrino` |  | `regime.single_momentum_neutrino` (regime_approximation) is not discharged: Relativistic neutrinos in the early sound integral and single-momentum massive species in the distance |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

- Assumptions: 0 discharged, 2 postulates, 14 calibration floor, 7 burn-down targets, 17 tested domain

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=108252544686505225313284657592274999705/10633823966279326983230456482242756608 dimensionless (~10.18002))  [assumptions=18, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[731515301659009/35184372088832, 5852122413273661/281474976710656] (~[20.790915, 20.790915]))  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[285656462539053747145/9223372036854775808, 142828231269552907749/4611686018427387904] (~[30.970936, 30.970936]))  [assumptions=30, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=14, ontology=2]
