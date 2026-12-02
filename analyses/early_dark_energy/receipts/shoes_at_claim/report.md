# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-19b24d30642a0c491cc4044b46cc591d853f22b5db3e3b430bed01f48115f77b`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `42bc5ddfc23a725486017c7480304cbc82b8cc073cb711a2abfd2112013c2d63`
- Inputs SHA-256: `740245848a3b16d3d9701648603c2cb0f1424772d3a3331c79c01588f90c4333`
- Body SHA-256: `a08ad8251b01fbd73de6473692d892857d7bf137eafd92cd2df7f3e3004612f6`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=9, candidate_assumptions=10, price=25
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 5 |
| `systematics_limited` | 1 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     SYSTEMATICS_LIMITED(valcin_stellar_scale): chi2 without systematics >= 393422012287401055230538557663855934237/42535295865117307932921825928971026432, feasible chi2 with systematics <= 270387901748972947887851693752052757099/42535295865117307932921825928971026432  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=314063107304927421134361627692353281257145/43556142965880123323311949751266331066368 dimensionless (~7.210535))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1696943132111032639850652636044243712583978309609/609354624814103006447207913180168577854337304100 dimensionless (~2.78482))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=36, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=787190720827102633380613856839375285683387979220569/2639837332428943396005405729093786204253528155750400 dimensionless (~0.298197))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2353328443173821/70368744177664, 1176664221587141/35184372088832] (~[33.442809, 33.442809]))  [assumptions=7, ontology=1]
