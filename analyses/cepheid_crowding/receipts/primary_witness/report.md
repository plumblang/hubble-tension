# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-9d57650929c0e2f2ae2f4470f641b42191acb906f5579b5a38088f230f6f3f35`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `15158ba194218ba118bdb2c7f1f09d643858d7e6e7c6e2dfaeee2ed4f6413624`
- Inputs SHA-256: `efd9d44ff5f25bacaba3bc606ab450438079334a6e943c11bfd5b13a0b8aa02b`
- Body SHA-256: `e4005cabad2556b3ceb1b81064f08021b1b53f5fd1fa544b3bdb19772a64e5e2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=2, price=6
- Unsatisfied Conditioning: calibration.pantheon_cepheid_distances

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 8 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=125166320811138112240729712316246909537/1361129467683753853853498429727072845824 dimensionless (~0.091958))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=246487564065750248615162548872328508963/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1093889967359250083968947659861236688252013/174224571863520493293247799005065324265472 dimensionless (~6.27862))  [assumptions=10, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=14864955176238123739596600207472481914499897892481/13154638780217017480898342267759387724789756877956 dimensionless (~1.130016))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=7066037791995669177921420260719170675075666831/1973827947540204899400563406250000000000000000 dimensionless (~3.579865))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1046442970526237130355/18446744073709551616, 1074045368139265468917/18446744073709551616] (~[56.727787, 58.224116]))  [assumptions=78, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=629463174488907944940261176032847394687543621473641/2639837332428943396005405729093786204253528155750400 dimensionless (~0.238448))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::ladder  BLOCKED(IncompatibleConditioning): `pantheon_plus_calibrator_mb` is conditioned on `pantheon_cepheid_calibration` requiring `calibration.pantheon_cepheid_distances`, which the model does not grant  [assumptions=15, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=10, ontology=0]
