# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-31f3cf87c5bb6392935a8615e2ad17b0ea04f8cc6a5abf48e90d2862bedb5b27`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `96fa279d070560bdc8c86db6d769e0c5df0a365085b893a2e5fbb5ffc9f806fb`
- Inputs SHA-256: `446e3f84e7490e5c7fc0da6bd7e3693dc8fcf95aa7023a9c7da1e34475a32c6b`
- Body SHA-256: `749bb545b83aedad3f8f016b280e3b1869576a5fd494d15a8fb9c47dc90fcdbe`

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
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=314063107304927421134361627692353281257145/43556142965880123323311949751266331066368 dimensionless (~7.210535))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_2018_dh]; joint chi2 >= 14332221766329581282116830677198155734737528161/1474560000000000000000000000000000000000000000  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=40, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=787190720827102633380613856839375285683387979220569/2639837332428943396005405729093786204253528155750400 dimensionless (~0.298197))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2353328443173821/70368744177664, 1176664221587141/35184372088832] (~[33.442809, 33.442809]))  [assumptions=7, ontology=1]
