# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-6a60cefcb9729a9effcd919241c613d85510e2df014fd2ed1bb80bc0e4753778`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `bb56d1bf295a7c42078ab261bedb6db85b35a554cb4ca7f3bb1d4ba2614435c6`
- Inputs SHA-256: `d9d1975f63156376979ce1d12f75f2b6f9242b11a80d303558f80aba33af679c`
- Body SHA-256: `e6774b1544d9421615bc960a07ad34eb01c8e49c5d82dc3191d3bcc70c660b39`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1004031127146622361917/18446744073709551616, 1004031127146622361919/18446744073709551616] (~[54.428636, 54.428636]))  [assumptions=39, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=7, ontology=1]
