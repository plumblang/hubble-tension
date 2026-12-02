# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-70fa0b10a65db46933857667d141c979f2707cf9352255f763f6bb1cfae460c5`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `ec31c67fafb408da16d51e3e0291adb6b4b890b3606076dd97fadcf9a890112e`
- Inputs SHA-256: `a202802f566524fcc2a25af594129885411f865d1911a5b3009be563e8b2f689`
- Body SHA-256: `1174d70517a4a74cea53b23bd84cc1a415036e8b6ef6d8981c58f86a147a1d2b`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=9, candidate_assumptions=10, price=23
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

  - std.cosmology.hubble_backbone::age SYSTEMATICS_LIMITED(valcin_stellar_scale): chi2 without systematics >= 393422012287401055230538557663855934237/42535295865117307932921825928971026432, feasible chi2 with systematics <= 270387901748972947887851693752052757099/42535295865117307932921825928971026432  [assumptions=8, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=314063107304927421134361627692353281257145/43556142965880123323311949751266331066368 dimensionless (~7.210535))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::deuterium CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_2018_dh]; joint chi2 >= 14332221766329581282116830677198155734737528161/1474560000000000000000000000000000000000000000  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=37, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=787190720827102633380613856839375285683387979220569/2639837332428943396005405729093786204253528155750400 dimensionless (~0.298197))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[2353328443173821/70368744177664, 1176664221587141/35184372088832] (~[33.442809, 33.442809]))  [assumptions=7, ontology=1]
