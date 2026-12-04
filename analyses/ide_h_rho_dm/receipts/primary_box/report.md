# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-a8857fa1823add60902d8a90f2a8140c33b21d4ca424f9c2ef2888730624ad70`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `245690c44a663d665320102fcc6ea93a5bb31affe959ce82608829234bce24a4`
- Inputs SHA-256: `0740a631fddf977f10dd48468aa760c8b870a1e69c22acedce01ff588a9d53fe`
- Body SHA-256: `38279fb570fe4d9413318fdb9ae0d9f043d3181d7913ca7e0e7b6609e0cc8f77`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=15, candidate_assumptions=9, price=103
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 4 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=106653489556135255213843329155720439515/340282366920938463463374607431768211456 dimensionless (~0.313426))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2195128416900502624906453690117750962208899/348449143727040986586495598010130648530944 dimensionless (~6.29971))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=39, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2326381014246621/70368744177664, 4652762028494159/140737488355328] (~[33.059863, 33.059863]))  [assumptions=10, ontology=1]
