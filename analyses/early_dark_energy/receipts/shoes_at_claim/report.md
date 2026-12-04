# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-1b25b7d66294da6add9a9bf3f89277aaa389807459b65b407892e5ef3e448c54`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `5ec0a158865a3132da9251b501023ffb090ebadda90e872fde98d6595f85b69b`
- Inputs SHA-256: `17f118053b368da82ff7bec3947d2ce793007287ddbb9a6fd014eed7e132aa35`
- Body SHA-256: `e66f04fd5940865c952dfde7a22274fd0ed57cd14cb06f1e8984a16179ebdd89`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=9, candidate_assumptions=10, price=25
- Also: `vacuous`, `systematics_limited`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `systematics_limited` | 1 |

## Findings

  - std.cosmology.expansion::age     SYSTEMATICS_LIMITED(valcin_stellar_scale): chi2 without systematics >= 393422012287401055230538557663855934237/42535295865117307932921825928971026432, feasible chi2 with systematics <= 270387901748972947887851693752052757099/42535295865117307932921825928971026432  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=314063107304927421134361627692353281257145/43556142965880123323311949751266331066368 dimensionless (~7.210535))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1696943132111032639850652636044243712583978309609/609354624814103006447207913180168577854337304100 dimensionless (~2.78482))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[922378356784565982819/18446744073709551616, 461189178392282991411/9223372036854775808] (~[50.002231, 50.002231]))  [assumptions=39, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=787190720827102633380613856839375285683387979220569/2639837332428943396005405729093786204253528155750400 dimensionless (~0.298197))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2353328443173821/70368744177664, 1176664221587141/35184372088832] (~[33.442809, 33.442809]))  [assumptions=7, ontology=1]
