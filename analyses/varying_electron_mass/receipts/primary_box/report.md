# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-6c89382d3eff644496236b70441a4c0a99755a8eee3fe8bc6c7692828be1e26f`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `1e12965604c454a3ccdc13fb5d5eb68bff15943478bfadcc8cf0acd7003a41cf`
- Inputs SHA-256: `192348e1bc78a428a06e150543c75acb0e71177c2a69a3a49b62454d1f3b9a77`
- Body SHA-256: `d8399cb9a92ea027ad4e5bc8f872321fd76b800f0ac8f6b64bbc1fac3f929cb0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=11, price=22
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=147816097029340521248059452843683516335/85070591730234615865843651857942052864 dimensionless (~1.73757))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2245740607483019191149891111065436003270327/348449143727040986586495598010130648530944 dimensionless (~6.444959))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=409996096896333964096103924783429809553917179713041/346105288043196166831790482113932550672788124476100 dimensionless (~1.184599))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=39, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=127172468291980695191687218739067973039032774496081/660860883576053881557605858668817148084022214716900 dimensionless (~0.192435))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8188130398850127/281474976710656, 8188130398851921/281474976710656] (~[29.090083, 29.090083]))  [assumptions=8, ontology=1]
