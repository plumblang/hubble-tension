# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-0e15e01a22f08e3f2ffddbad481deb90c7f7cb550dff9a7039b4184e78cb8e20`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `08da1f3754bbe485d386831f623576fff18b3014fe5cf581758ec4efaa6fbd3c`
- Inputs SHA-256: `0982f6bdc7500df8edff3faa0e0e05b2daa1f18cd3ce2e97595ed661d1ff1ce2`
- Body SHA-256: `4241415b014f0677be884d4338885fa6df92b765485252f2415a0a1fc318224b`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=9, price=5
- Unsatisfied Conditioning: calibration.pantheon_disjoint

## Open Goals

12 open: broken_premise=1  unproved_assumption=11

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | supply a reviewed bridge granting `calibration.pantheon_disjoint` for `pantheon_plus_disjoint_sn` |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` |  | `regime.bbn_equivalent_radiation` (regime_approximation) is not discharged: Constant equivalent radiation at weak freezeout |
| `unproved_assumption` | `regime.blackbody_photon_gas` |  | `regime.blackbody_photon_gas` (regime_approximation) is not discharged: The CMB monopole is a Planck spectrum, so its energy density is a_rad * T^4. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.fields_central_rates` |  | `regime.fields_central_rates` (regime_approximation) is not discharged: Fields et al., arXiv:1912.01132v1, Eqs. 16–17 and A24, central rates, neutron lifetime 879.4 s and T_CMB = 2.7255 K. Off-pivot sensitivity has no uniform residual certificate. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.hyrec_camb_epochs` |  | `regime.hyrec_camb_epochs` (regime_approximation) is not discharged: Standard drag and optical-depth epochs from local HyRec-2 fits with CAMB convention offsets |
| `unproved_assumption` | `regime.linearized_theta_star` |  | `regime.linearized_theta_star` (regime_approximation) is not discharged: First-order response at the DESI early-CMB mean densities. The 0.00002161 rad triangle bound combines the 0.0000215 rad flat T1 certificate in scripts/certify_theta.py at plumb-hubble 79c9fb92e0b4b2a791eb3288c64f59e5f10cbc46 with the affine coefficient change. It covers h in [0.6, 0.8], omega_b in [0.0214, 0.0234], omega_bc in [0.13, 0.15], and N_eff = 3.046 with the same background and recombination prescriptions. A uniform bound relative to a Boltzmann and recombination calculation remains open. |
| `unproved_assumption` | `regime.radiation_matter_drag` |  | `regime.radiation_matter_drag` (regime_approximation) is not discharged: Relativistic neutrinos and negligible early dark energy |
| `unproved_assumption` | `regime.single_momentum_neutrino` |  | `regime.single_momentum_neutrino` (regime_approximation) is not discharged: Relativistic neutrinos in the early sound integral and single-momentum massive species in the distance |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 8 |

- Assumptions: 0 discharged, 2 postulates, 21 calibration floor, 11 burn-down targets, 22 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=415122067111000208007308975428564309631/340282366920938463463374607431768211456 dimensionless (~1.219934))  [assumptions=8, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837201241/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=7, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[416266167325566203099/18446744073709551616, 104066541831391550775/4611686018427387904] (~[22.565834, 22.565834]))  [assumptions=50, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=9, ontology=0]
