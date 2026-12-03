# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-ee7a07755963dd9301509d82dccdb6c81b63201b596dca810047ab39b91343a4`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `cb6d5797b4aaf80bae67b81633daa6e3dc3c3ea916cbda2037fe62c25d3a6a5b`
- Inputs SHA-256: `1e7456511ec4c41766ac768ef4d34e98d16ee1c18e18bd58afefba0c180f8d32`
- Body SHA-256: `1161c15f0853fc670bdc6fe69370ed5bfcd28e60042533e73aac71b29b47d84c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=10, candidate_assumptions=12, price=19
- Also: `vacuous`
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=147816097029340521248059452843683516335/85070591730234615865843651857942052864 dimensionless (~1.73757))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2245740607483019191149891111065436003270327/348449143727040986586495598010130648530944 dimensionless (~6.444959))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=310566841727125679501542008962208578134760478784/4768793610620555372543954043571126076935072302225 dimensionless (~0.065125))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=44, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2046629142125559/70368744177664, 4093258284252017/140737488355328] (~[29.084349, 29.084349]))  [assumptions=9, ontology=1]
