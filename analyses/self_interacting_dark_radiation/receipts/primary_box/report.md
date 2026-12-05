# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-6e22cda1ca9dd176359a58bd1beecc95586b2fd216d06e616ce107b38c415686`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `d20c1f0a141da51ed38d2983cc889407dc56f353f3c63a434a76f9183828a332`
- Inputs SHA-256: `da92833e328236849d57c99d35277150f1d599bc0a8a7e4516eec654d4511321`
- Body SHA-256: `45a2d86c0c4f6b6263359c2ba240dda97a3b6ba7dbd6c693beb965873df83c54`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=10, candidate_assumptions=14, price=21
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=147816097029340521248059452843683516407/85070591730234615865843651857942052864 dimensionless (~1.73757))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2245740607483019191149891111065436003468819/348449143727040986586495598010130648530944 dimensionless (~6.444959))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=354573264834800954515250554988554224117/5444517870735015415413993718908291383296 dimensionless (~0.065125))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1059279982020064339795/18446744073709551616, 1059279982020064339797/18446744073709551616] (~[57.423683, 57.423683]))  [assumptions=45, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2046629142125559/70368744177664, 4093258284252017/140737488355328] (~[29.084349, 29.084349]))  [assumptions=9, ontology=1]
