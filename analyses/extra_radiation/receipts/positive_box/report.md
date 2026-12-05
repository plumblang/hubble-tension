# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-3d9df64e3042c686f929927c9297b5a3583a6f831e0e581fe1e1330d5e47d1b5`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `e36d5932cbd124f463131645c01e22e648118fb4aa8c37fc4667acad926290a6`
- Inputs SHA-256: `3e8e40028edd46beb890457c3ad299d0f2a9b04cfe9d8db3248aaf6114e6fc87`
- Body SHA-256: `7f7ff7862ebc955378116ad0ea977be4adb69254275c0063d641afcbe6d7268e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=10, candidate_assumptions=13, price=20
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=343127422944689448902488182900147457723/2722258935367507707706996859454145691648 dimensionless (~0.126045))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=484225013909954446445088470883816949386761/43556142965880123323311949751266331066368 dimensionless (~11.117261))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=163089034203058762492519083157924187355/85070591730234615865843651857942052864 dimensionless (~1.917102))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[970214754965343596343/18446744073709551616, 970214754965343596345/18446744073709551616] (~[52.595447, 52.595447]))  [assumptions=44, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8184688493191605/281474976710656, 4092344246596705/140737488355328] (~[29.077855, 29.077855]))  [assumptions=8, ontology=1]
