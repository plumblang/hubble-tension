# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-cbc8a9c25ad2becaf1a13fdb528fbb4abd3e657b9041a9480c5118e866fa63ef`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `220e687599bd840309c343c0b8509ea1e57f358a3c0671fc5982c53bd936ea66`
- Inputs SHA-256: `fc25bd1a7cd081bb7d35caef8f1fbc2de4f4befae91ae343c0abd21690b6d117`
- Body SHA-256: `99cc2935b48ab75bd1bb7f1356543fcd94cee5f6ed66052f343a87d9d4d63f32`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=17, candidate_assumptions=6, price=43
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 5 |
| `compared` | 2 |
| `unresolved` | 2 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=71840136152017854615791132828529493779/42535295865117307932921825928971026432 dimensionless (~1.688953))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=30, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[8592916934932619/144115188075855872, 8592916934933369/144115188075855872] (~[0.059625, 0.059625]))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::sn_shape UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=7, ontology=1]
