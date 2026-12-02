# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-69bdc14c8b2676979797f7f10336d48724684ef2d9d1b4047d1afe6914af02dc`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `164cf2a2bc9e1249b71294aa107161c929fe8935a27577064372709043d54523`
- Inputs SHA-256: `52ff546aad57ef2d1fe1b9bb048439be5d8bd6e773fd25894c9a7400c6ff855b`
- Body SHA-256: `8238f2074e80d8f209263b3ba0f6d36307c4bdb9d3212a4a2b6c5085c1210785`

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

  - std.cosmology.hubble_backbone::age SYSTEMATICS_LIMITED(valcin_stellar_scale): chi2 without systematics >= 393422012287401055230538557663855934237/42535295865117307932921825928971026432, feasible chi2 with systematics <= 270387901748972947887851693752052757099/42535295865117307932921825928971026432  [assumptions=8, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=314063107304927421134361627692353281257145/43556142965880123323311949751266331066368 dimensionless (~7.210535))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=1696943132111032639850652636044243712583978309609/609354624814103006447207913180168577854337304100 dimensionless (~2.78482))  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_backbone::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=36, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=787190720827102633380613856839375285683387979220569/2639837332428943396005405729093786204253528155750400 dimensionless (~0.298197))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[2353328443173821/70368744177664, 1176664221587141/35184372088832] (~[33.442809, 33.442809]))  [assumptions=7, ontology=1]
