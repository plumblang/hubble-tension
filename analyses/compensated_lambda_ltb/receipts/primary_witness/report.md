# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-9b1195285ec4d0488b9b5fa1e00b4f1147d5cf0e46ab07227e73a953ba4fc0c7`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `b4949176996734200cdc5409d5fc986205c4657a665b397557660971ac8d1f09`
- Inputs SHA-256: `8a044572a5329ccc1476f1682b8df2086a942b7cf344fa81dc2d004e5c8c6fac`
- Body SHA-256: `767c7a2f15de8b52e0061a1a50a17867aabbca0e5d9d8f57902742c63368cc41`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=22, dropped_assumptions=12, candidate_assumptions=14, price=37
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.pantheon_disjoint, regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

11 open: broken_premise=3  unproved_assumption=8

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | supply a reviewed bridge granting `calibration.pantheon_disjoint` for `pantheon_plus_disjoint_sn` |
| `unproved_assumption` | `regime.cand.drag_transport` |  | `regime.cand.drag_transport` (regime_approximation) is not discharged: The exterior dust carries an initially isotropic, comoving ruler. Its effective early matching and DESI template transfer are unqualified. |
| `unproved_assumption` | `regime.cand.exterior_ray` |  | `regime.cand.exterior_ray` (regime_approximation) is not discharged: Outside the matching radius, use the flat dust-Lambda solution with the redshift and area distance transported across the central patch. |
| `unproved_assumption` | `regime.cand.shallow_distances` |  | `regime.cand.shallow_distances` (regime_approximation) is not discharged: At the rounded Eq. (21) geometry, interpolate the inner distance between the central Hubble slope and boundary distance using P3. Supernova flow corrections and compression require model-specific transfer. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.fields_central_rates` |  | `regime.fields_central_rates` (regime_approximation) is not discharged: Fields et al., arXiv:1912.01132v1, Eqs. 16–17 and A24, central rates, neutron lifetime 879.4 s and T_CMB = 2.7255 K. Off-pivot sensitivity has no uniform residual certificate. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 3 |
| `compared` | 6 |

- Assumptions: 0 discharged, 3 postulates, 17 calibration floor, 8 burn-down targets, 54 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=128466203851676805352792427957859040151/340282366920938463463374607431768211456 dimensionless (~0.377528))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=272888136313095751933383183173424015663079/43556142965880123323311949751266331066368 dimensionless (~6.265204))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=986236508183151292653129457979144657733154296875/274031556999544297163190906134303066185487351808 dimensionless (~3.598989))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[30311776869915112909/4611686018427387904, 121247107479660451637/18446744073709551616] (~[6.572819, 6.572819]))  [assumptions=56, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=151010502545902225707319159021655290837/680564733841876926926749214863536422912 dimensionless (~0.22189))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=10, ontology=1]
