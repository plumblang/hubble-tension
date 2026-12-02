# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-6a80e7cbaffc79ef2c300f4fd6301a31793294895a2723dcd8c4fa90e5e14b98`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `6fddae137c6bfc480c6c412cef16906f8daccbdeeb566c34fc0a877198bbb12d`
- Inputs SHA-256: `8bd40530bd5ee9aa3e5266126bd26ffaf1510dfeef3f0e37548f30afcf9cf6a8`
- Body SHA-256: `cf923e9d639c46b492d2eea55055860b040a6d36273d33c451387dbb4b164f19`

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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=147816097029340521248059452843683516335/85070591730234615865843651857942052864 dimensionless (~1.73757))  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=2245740607483019191149891111065436003270327/348449143727040986586495598010130648530944 dimensionless (~6.444959))  [assumptions=7, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=409996096896333964096103924783429809553917179713041/346105288043196166831790482113932550672788124476100 dimensionless (~1.184599))  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_backbone::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=38, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=127172468291980695191687218739067973039032774496081/660860883576053881557605858668817148084022214716900 dimensionless (~0.192435))  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[8188130398850127/281474976710656, 8188130398851921/281474976710656] (~[29.090083, 29.090083]))  [assumptions=8, ontology=1]
