# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-f6160dcb12bfb89f0126d04dd69f8b3a120cdb5f88cb51029df07426bc1c75be`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `56a5321d705106542d63a328a2741dc429dd5d54bf2f9d191f41de9d32ace992`
- Inputs SHA-256: `fee18d88b88599970353e2ad124278e3a3bd254362bf73ec2d12cb0fb6ca020f`
- Body SHA-256: `5052a7972fbd63151f4065f032e00b94f61c495e1c7ea39b7092b74aa7dd89fe`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=5, price=7
- Unsatisfied Conditioning: calibration.pantheon_cepheid_distances
- Fixed Parameters: `fraction = 1`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 8 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=250332641622276224481455296882859505717/2722258935367507707706996859454145691648 dimensionless (~0.091958))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=246487564065750248615088988768047663343/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=17, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2187779934718500167937895319722473376689575/348449143727040986586495598010130648530944 dimensionless (~6.27862))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=384524593647604221505693963306815358681/340282366920938463463374607431768211456 dimensionless (~1.130016))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=7066037791995669177921420260719170675075666831/1973827947540204899400563406250000000000000000 dimensionless (~3.579865))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[524069645244027649845/9223372036854775808, 262034822622043840411/4611686018427387904] (~[56.819745, 56.819745]))  [assumptions=81, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=324558208603815608030919166601677354793/1361129467683753853853498429727072845824 dimensionless (~0.238448))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::ladder  BLOCKED(IncompatibleConditioning): `pantheon_plus_calibrator_mb` is conditioned on `pantheon_cepheid_calibration` requiring `calibration.pantheon_cepheid_distances`, which the model does not grant  [assumptions=15, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=10, ontology=0]
