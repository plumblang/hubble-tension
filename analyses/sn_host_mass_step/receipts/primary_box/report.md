# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-1bc16f2b54bf5743e8ad58cdff366d6e5ae0ef9c95fc000f7c7d55c1fe8fe5cc`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `dc114ddc9cd0d5c42166520ba6c4025456fb62a964f322fcc7e1ee31a68f378f`
- Inputs SHA-256: `11bafd1f9d4a9398eaf73a7e6f65046e208cd622c8f441e3f1918d220ded061c`
- Body SHA-256: `074466784f67a503ca3621ed01dc1270f7f59b37fa54412a07d52c20e502f7fa`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=6, price=5
- Unsatisfied Conditioning: calibration.pantheon_disjoint

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 8 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=8, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=7, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[416266167325566203099/18446744073709551616, 104066541831391550775/4611686018427387904] (~[22.565834, 22.565834]))  [assumptions=50, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=9, ontology=0]
