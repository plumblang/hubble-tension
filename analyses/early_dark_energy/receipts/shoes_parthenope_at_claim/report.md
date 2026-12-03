# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-f38361e9375f38389720035ecfa5cd65a51084e551f823cef1d2ba3b52cc8d48`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `9e0f3a85f58d82b207a42ba20a0e0adce99c542208c5b2bf60dd1f0d1fe9d716`
- Inputs SHA-256: `cc26a47e311dd87fc638b55133000e6b0f500b7698b231a71b59a907d035fcd0`
- Body SHA-256: `4fa3e32b5cf69c243ff5c144cc453b3a9e37ec26c7f21b6a2f117ef55d78617a`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=9, candidate_assumptions=10, price=23
- Also: `uncovered`, `vacuous`, `systematics_limited`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 4 |
| `conflict` | 2 |
| `systematics_limited` | 1 |

## Findings

  - std.cosmology.expansion::age     SYSTEMATICS_LIMITED(valcin_stellar_scale): chi2 without systematics >= 393422012287401055230538557663855934237/42535295865117307932921825928971026432, feasible chi2 with systematics <= 270387901748972947887851693752052757099/42535295865117307932921825928971026432  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=314063107304927421134361627692353281257145/43556142965880123323311949751266331066368 dimensionless (~7.210535))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::deuterium CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_2018_dh]; joint chi2 >= 14332221766329581282116830677198155734737528161/1474560000000000000000000000000000000000000000  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=39, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=787190720827102633380613856839375285683387979220569/2639837332428943396005405729093786204253528155750400 dimensionless (~0.298197))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2353328443173821/70368744177664, 1176664221587141/35184372088832] (~[33.442809, 33.442809]))  [assumptions=7, ontology=1]
