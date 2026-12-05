# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-b29012a876725138a1196c16f2325f5f76fc3010a862fdc36cc07bb31af8c74d`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `7e74e07b43d123823d05e8b2375cf9c52a061099177cbd4bbe15950e5ef7f947`
- Inputs SHA-256: `5b34851aaaabd40e0c8afdaed526a9ee963c3c510ebd82c3e82131a09686a92a`
- Body SHA-256: `36da7158e0a6d314b61f2722af5ff831083537fa1f8bb12a1de926fc99e6ebdf`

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
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=94407152510941198926519155036274890599/10633823966279326983230456482242756608 dimensionless (~8.878006))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[119680509047132844629/2305843009213693952, 478722036188531378517/9223372036854775808] (~[51.903147, 51.903147]))  [assumptions=44, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=28546104325828503273549331934262853783984375/402807210148459380493988911299711029701771264 dimensionless (~0.070868))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8184688493191605/281474976710656, 4092344246596705/140737488355328] (~[29.077855, 29.077855]))  [assumptions=8, ontology=1]
