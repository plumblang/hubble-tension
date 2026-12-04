# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-ec68aeb088c8b5e28f51a506c3c4f46369fe3df4c4ae677acf61b4993ed1f0d2`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `519fe1fbe8af25160892cbf0e8ccbdb5f2c9eb364d73c95467339a368ce891a3`
- Inputs SHA-256: `75c7dd2806a8d7bca6dcdca3f72b47c63fb117e80296809968ad61b0b00102af`
- Body SHA-256: `4bf9cd81e8f5773ec16b01a08c1219e0864711a82929d9b3c0b0685892d42024`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=13, candidate_assumptions=13, price=42
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 4 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2=1237562041/625000000 dimensionless (~1.980099))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=16, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=8859401116963307516116399405536100784829613/1393796574908163946345982392040522594123776 dimensionless (~6.356309))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=66, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=12, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=19, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2313829528201819/70368744177664, 2313829528202277/70368744177664] (~[32.881495, 32.881495]))  [assumptions=15, ontology=1]
