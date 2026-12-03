# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-ce9f93fae2de4a39d0df823ce4578771951144d59bcb8d0ab1b389792f4a153e`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `436004dc3fd011be2cd907ef8b226ee93f9a24b97b0b4460a64414b1531305a6`
- Inputs SHA-256: `bffd9e33e25b137f64721916df78f9ea09de631408a5102c6a49180bfadaf3c3`
- Body SHA-256: `4ff332112b093f4e413a335492259c7dc1a4cb5389a9ea23d96fff9b744c88fb`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=22, candidate_assumptions=1, price=31
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.cluster_clock, calibration.pantheon_cepheid_distances, calibration.pantheon_disjoint, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 8 |
| `blocked` | 8 |

## Findings

  - std.cosmology.expansion::age     BLOCKED(IncompatibleConditioning): `valcin_2026_gc_age` is conditioned on `stellar_age` requiring `calibration.cluster_clock`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion::ladder  BLOCKED(IncompatibleConditioning): `pantheon_plus_calibrator_mb` is conditioned on `pantheon_cepheid_calibration` requiring `calibration.pantheon_cepheid_distances`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=3, ontology=1]
