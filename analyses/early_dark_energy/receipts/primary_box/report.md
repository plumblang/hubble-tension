# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-3e380aa6d24e6785fdf755d809f16f916b89a0f658ec0f4c676aa374a65f03f2`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `bb56d1bf295a7c42078ab261bedb6db85b35a554cb4ca7f3bb1d4ba2614435c6`
- Inputs SHA-256: `d9d1975f63156376979ce1d12f75f2b6f9242b11a80d303558f80aba33af679c`
- Body SHA-256: `23f6d339dc570fc1405a7bba23c36dd1af9f0092b6658357aec966e9b34c4cb1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=9, candidate_assumptions=12, price=22
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=415122067111000208007308975428564309631/340282366920938463463374607431768211456 dimensionless (~1.219934))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837201241/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1004031127146622361917/18446744073709551616, 1004031127146622361919/18446744073709551616] (~[54.428636, 54.428636]))  [assumptions=39, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=7, ontology=1]
