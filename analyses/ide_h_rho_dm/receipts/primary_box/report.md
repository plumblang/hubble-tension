# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-4565a9f25f9e664d70598ca6274bebd1a3f5666a84e2b1bfb4396d6c080a180c`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `40b70f9377688d2164b341c2f48da2fba71496661516fdc11d4c38ff3d958839`
- Inputs SHA-256: `6235111e5a69d8522997eb4801db052b27ac8052a0c5ae9865aabd68004120fd`
- Body SHA-256: `93917756638ef9dda264439ba5a81612774c3273f09d5f82f12e7ef4c3ee5c50`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=15, candidate_assumptions=9, price=103
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 4 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=426613958224541020855373316622881758387/1361129467683753853853498429727072845824 dimensionless (~0.313426))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2195128416900502624906453690117750962376401/348449143727040986586495598010130648530944 dimensionless (~6.29971))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=39, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2326381014246621/70368744177664, 4652762028494159/140737488355328] (~[33.059863, 33.059863]))  [assumptions=10, ontology=1]
