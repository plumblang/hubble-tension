# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-740c8f67ab12511555745c5728babcc53949e657db8e8cc3852fdecdf7279327`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `d7a5c0f1d6153dd0e619515ecd74c5b4300d2cb4535af149ce5409aacacc36dc`
- Inputs SHA-256: `38ab8146e96ccb36c9d7bd41e92a50794a428d9895767e4bd6d5d6c636f58e8b`
- Body SHA-256: `73e4dcc9dbc9b3c26260aa27ff28f49f72b81bcec531a023f14780d2d572fa00`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=16, dropped_assumptions=15, candidate_assumptions=5, price=32
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.cluster_clock, calibration.pantheon_disjoint, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 5 |
| `compared` | 4 |

## Findings

  - std.cosmology.expansion::age     BLOCKED(IncompatibleConditioning): `valcin_2026_gc_age` is conditioned on `stellar_age` requiring `calibration.cluster_clock`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=118453155603178864460584594267535757393/42535295865117307932921825928971026432 dimensionless (~2.78482))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[56871625244669579657/18446744073709551616, 28435812622334789829/9223372036854775808] (~[3.083017, 3.083017]))  [assumptions=19, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=202942142237816362588415368834420287301/680564733841876926926749214863536422912 dimensionless (~0.298197))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=6, ontology=1]
