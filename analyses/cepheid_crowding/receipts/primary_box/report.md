# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-f5a019239ef70e93be0c2a1d7167f9ec685222d5b8a5bcf7b65e6ac63b73514c`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `ff4d1573d62fc162a04ba335cdbf4814298f47f92fcfff4d1495779718788d83`
- Inputs SHA-256: `3ed935cbf7ed9fc4853c91438a9e287b5639944d36419c13237254ba9f66cf32`
- Body SHA-256: `1ac0c86fd970870e92ff1d2887d49623e44348cae5336cc64d22fe8f4e633977`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=5, price=7
- Unsatisfied Conditioning: calibration.pantheon_cepheid_distances

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 8 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=415122067111000208007308975428564309631/340282366920938463463374607431768211456 dimensionless (~1.219934))  [assumptions=7, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837201241/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=6, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[273064125046924193307/4611686018427387904, 546128250093906779191/9223372036854775808] (~[59.211344, 59.211344]))  [assumptions=46, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=5, ontology=0]
  - std.cosmology.expansion::ladder  BLOCKED(IncompatibleConditioning): `pantheon_plus_calibrator_mb` is conditioned on `pantheon_cepheid_calibration` requiring `calibration.pantheon_cepheid_distances`, which the model does not grant  [assumptions=10, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=6, ontology=0]
