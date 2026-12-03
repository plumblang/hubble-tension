# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-61239a3237ede73466130d08f11f004a8eba0f01b47cb4828e9729116467c7d3`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `c3bb582002752ff70c31e331341160380e46e47b5058ec8f0067ccc4c6bab879`
- Inputs SHA-256: `44d0fa1da490ac0e294747ccdc59f461883f387593a2b149ffec00ce49b847ae`
- Body SHA-256: `e9ffa1b64a98fb64b83abff6a8c8d84dde37aaa6151d792bed07ab7006612a86`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=4, dropped_assumptions=2, candidate_assumptions=6, price=6
- Also: `uncovered`, `unresolved`
- Unsatisfied Conditioning: calibration.pantheon_disjoint

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 5 |
| `conflict` | 2 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=84249649113639636194996787173780007919/21267647932558653966460912964485513216 dimensionless (~3.961399))  [assumptions=10, ontology=0]
  - std.cosmology.expansion::bao     UNRESOLVED(OptimizerInconclusive): certified bounds and feasible witnesses did not decide the fixed chi2 budget within the search limits  [assumptions=15, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=5174631408400141283350328833939156953894809/696898287454081973172991196020261297061888 dimensionless (~7.425232))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=14864955176238123739596600207472481914499897892481/13154638780217017480898342267759387724789756877956 dimensionless (~1.130016))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::early   CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [planck_pr4_camspec_compressed]; joint chi2 >= 67683656021466029000528103792118395283097346307724921772465938104554356156469968289/655916841683280156681209354199305563258234240005492931821568000000000000000000000  [assumptions=15, ontology=1]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,planck_pr4_camspec_compressed] force planck_pr4_camspec_compressed above its budget  [assumptions=69, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=629463174488907944940261176032847394687543621473641/2639837332428943396005405729093786204253528155750400 dimensionless (~0.238448))  [assumptions=10, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[3938041934208755/1152921504606846976, 3938041934209073/1152921504606846976] (~[0.003416, 0.003416]))  [assumptions=13, ontology=0]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=11, ontology=0]
