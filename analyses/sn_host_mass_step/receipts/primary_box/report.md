# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-d2655fcee636a4fc68881e84a959753a1e0e2b9a82ccfb346bc8d9f9e0dab789`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `1f0840d840836103d6e82b46854e702c0e900080bca19e748947687538793f17`
- Inputs SHA-256: `8144b2aed29bd03a8026ee4688b72e8c44d48a5b449be5a321940d356d4150f0`
- Body SHA-256: `890adbef6f338dc0946e0d6569fd4bda7503e07ba8876d5a63f26e002a204b8e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=9, price=5
- Unsatisfied Conditioning: calibration.pantheon_disjoint

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 8 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=415122067111000208007308975428564309631/340282366920938463463374607431768211456 dimensionless (~1.219934))  [assumptions=8, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837201241/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=7, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[416266167325566203099/18446744073709551616, 104066541831391550775/4611686018427387904] (~[22.565834, 22.565834]))  [assumptions=50, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=9, ontology=0]
