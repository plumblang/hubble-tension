# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-a767c4025a16ec4bbd8f55e3f6761663cf2c5c778f960f87890d5c60b662fc98`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `be029daa43bba99e8015ca56b09677de5f56729e74b45a516c20d7b7d5d413fb`
- Inputs SHA-256: `f61823ec8ab372c8375ab3f293e71b2c7a22a2492308417b700bb4f2a8294b98`
- Body SHA-256: `ce6cb896500deea6a0aa5b6872a9fd891b1b20825d563744d84e6c93e2d64e38`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=5, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=5
- Limits Exceeded: limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.dovekie_split

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=2, ontology=0]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=24, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=8, ontology=0]
