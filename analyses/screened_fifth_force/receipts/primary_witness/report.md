# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-7e20709e2a49f4c3d4edbe7355f1be0c3ae9cc9a643d191691a36ee07ec8d8d6`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `7fdcc151d86e54be5d60e06387d5c9164a4825481d298f59990259b30daa026a`
- Inputs SHA-256: `77dd6733cc3b44c2d66ed8a1837efd7fa40b88b050933542d03273228a8bf73b`
- Body SHA-256: `bdbe3ba734d6a34ff25ce777c520232f5f602603c738fbfa4d3a61b3dfd4cbe5`

## Audit Summary

- Status: `unresolved`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=4, price=7

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 9 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=245503780720119355792494353108200418149/2722258935367507707706996859454145691648 dimensionless (~0.090184))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=245284817825951069003124908253517299801/21267647932558653966460912964485513216 dimensionless (~11.533237))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=273504677020665014597476797203946894186237/43556142965880123323311949751266331066368 dimensionless (~6.279359))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=2054420680691403219513090729886887066278076171875/1644189341997265782979145436805818397112924110848 dimensionless (~1.249504))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2=7263861502424064609879304468750482990218185831/1973827947540204899400563406250000000000000000 dimensionless (~3.680088))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[524832349592180210831/9223372036854775808, 1077134619292338082605/18446744073709551616] (~[56.902437, 58.391585]))  [assumptions=86, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=10024774204846715999508748703992156684135331327428249/42238633893016341541946590056719752448599345775364100 dimensionless (~0.237337))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[4330766030371999/144115188075855872, 4330766030372377/144115188075855872] (~[0.030051, 0.030051]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1193541849471011/35184372088832, 149192731183905/4398046511104] (~[33.9225, 33.9225]))  [assumptions=10, ontology=1]
