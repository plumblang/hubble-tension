# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-cd6dfd587db7f6272260b05ff1a30697697b4759870e5463bee2954cb5dc459f`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `f9d8a19bed6a9b28e45cf3f910cd0b2918df36ed11d7f531e9775b3b5fce2167`
- Inputs SHA-256: `872f76f97b3e375170bdc9cb2e07835558da8fb3b0944228b59fd8c44e5415e1`
- Body SHA-256: `d83b5250ce1581e96f035548ffd3e1b903f7cd7a62878cf326ec087c454604fe`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=12, candidate_assumptions=11, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: clumping
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression
- Fixed Parameters: `b = 0.02270`, `cdm = 0.1216`, `clumping = 0.61`, `little_h = 0.7103`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=154973852883766409032293794065287241893/42535295865117307932921825928971026432 dimensionless (~3.643418))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=74164582878915729117487302652125890238870323/11150372599265311570767859136324180752990208 dimensionless (~6.65131))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=671612387410780175013313624698457963524748559121/1060745035747188266560410927137353369776384136900 dimensionless (~0.633152))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[497599409131391894097/9223372036854775808, 248799704565695947049/4611686018427387904] (~[53.949836, 53.949836]))  [assumptions=63, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=7342808950643704985030935737254927813325046357249/26398373324289433960054057290937862042535281557504 dimensionless (~0.278154))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[2259406652511447/281474976710656, 564851663127913/70368744177664] (~[8.027025, 8.027025]))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2508542267816435/70368744177664, 2508542267816911/70368744177664] (~[35.64853, 35.64853]))  [assumptions=10, ontology=1]
