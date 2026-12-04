# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-e5366597aef672b96b52854eae6cbe0fe5f81cd6fe5d6d0b9dd569e0dbd10c23`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `5a3a8d393ae678a3bcf2f2951ff596b980391612c978430b060defe24ce0174d`
- Inputs SHA-256: `212b187eefcf16c4274829246962764fe009815f5583f585ff21a8febcd95821`
- Body SHA-256: `039719f2143cee887479db6800ab686be9cab4d890fb5dd26794358fcbf5b09f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=12, candidate_assumptions=11, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: clumping
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=182766009713622754010149304070716176575/85070591730234615865843651857942052864 dimensionless (~2.148404))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2240137806898573724359224075509310496614079/348449143727040986586495598010130648530944 dimensionless (~6.42888))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1002479273001845553325/18446744073709551616, 1002479273001845553327/18446744073709551616] (~[54.34451, 54.34451]))  [assumptions=40, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8360828390216541/281474976710656, 4180414195109155/140737488355328] (~[29.703629, 29.703629]))  [assumptions=8, ontology=1]
