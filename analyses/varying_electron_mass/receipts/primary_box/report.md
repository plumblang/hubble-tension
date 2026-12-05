# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-8a9dd042973244943bc8d987e444658ecb10bed02ddef9b541d7841a9759f543`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `764a1ea2d0b0139887ce0659466f66c3685f0d5668ee624a901ef83ef7b5b161`
- Inputs SHA-256: `ce502f9949ce6634d2c6ae015158a847b42524ba76a2cd1be3819d14313ca25c`
- Body SHA-256: `986dc9cba624864fe0b093f3860783aecb6f9d73085e77c8723a8f376f8f7aa3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=13, price=23
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=147816097029340521248059452843683516407/85070591730234615865843651857942052864 dimensionless (~1.73757))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2245740607483019191149891111065436003468819/348449143727040986586495598010130648530944 dimensionless (~6.444959))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=403098268359363100747582473956183311679/340282366920938463463374607431768211456 dimensionless (~1.184599))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[955801429331265785043/18446744073709551616, 477900714665632892523/9223372036854775808] (~[51.814099, 51.814099]))  [assumptions=41, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=32741042474329637484878586960277605983/170141183460469231731687303715884105728 dimensionless (~0.192435))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8188130398850127/281474976710656, 8188130398851921/281474976710656] (~[29.090083, 29.090083]))  [assumptions=8, ontology=1]
