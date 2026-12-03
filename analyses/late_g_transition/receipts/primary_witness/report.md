# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-afa6aaac98a102b49e01a137f1229ae196ef154de60443ee0e97ddf912a1baf3`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `0aa2e882267fa5c5605e77a594bfd642c6633382c9014f6cc3f96dbb3362e6e1`
- Inputs SHA-256: `cce2a922ce597bce64f970b82d93b66ba4587d98078e40eec8f5978fba96cd52`
- Body SHA-256: `2b2fda3b264c6b0fe7b08c9f37145088a516cf052a4f2b8cee6d1e55d9e9bae9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=5, dropped_assumptions=20, candidate_assumptions=4, price=26
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.cluster_clock, calibration.pantheon_cepheid_distances, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 8 |
| `blocked` | 7 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion::age     BLOCKED(IncompatibleConditioning): `valcin_2026_gc_age` is conditioned on `stellar_age` requiring `calibration.cluster_clock`, which the model does not grant  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=9, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.expansion::ladder  BLOCKED(IncompatibleConditioning): `pantheon_plus_calibrator_mb` is conditioned on `pantheon_cepheid_calibration` requiring `calibration.pantheon_cepheid_distances`, which the model does not grant  [assumptions=13, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1403064066715105/35184372088832, 1403064066715447/35184372088832] (~[39.877479, 39.877479]))  [assumptions=9, ontology=1]
