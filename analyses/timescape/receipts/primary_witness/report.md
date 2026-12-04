# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-5243dcf4db59e1839caaf2fe29a7e1ec25d15dde7255638a25420c2cb6054677`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `d658def212dfdc6e65a5f1a27e31ddc48e01c9bf8a2474a4ae5ea333ea164bc9`
- Inputs SHA-256: `f269b17eccfa40230929950ff096e55f493edc1517e4b9cd38daa13974368108`
- Body SHA-256: `cd8ce49069bb035b071fc9986d11fdc0522e249f104ba195b71ef06d1942caad`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=17, candidate_assumptions=6, price=43
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression
- Fixed Parameters: `F = 0.675`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 5 |
| `compared` | 2 |
| `unresolved` | 2 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=71840136152017854615791132828529493779/42535295865117307932921825928971026432 dimensionless (~1.688953))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=9, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=30, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[8592916934932619/144115188075855872, 8592916934933369/144115188075855872] (~[0.059625, 0.059625]))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::sn_shape UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=7, ontology=1]
