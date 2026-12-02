# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-112db803ccca918eeb807f8d08733cfde66405338d0d479553821b7d94599223`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `0c6738cf14bc1ed5ff2ae012d4a6a7a923ca9ec97826be3756a37b50fb34ad8b`
- Inputs SHA-256: `8ea490b4143671ac55fbc6ef2f2c4d6277a4fa268d4c18222ddd7c2c355dab15`
- Body SHA-256: `fd5f53cbe2b6228874ff84be932a6567e00ec50af73184f60047299a233cf766`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=9, candidate_assumptions=10, price=25
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=250507592314507776382515180576128733471/42535295865117307932921825928971026432 dimensionless (~5.889405))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1152467130801891097398005167685152126228369/174224571863520493293247799005065324265472 dimensionless (~6.614837))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=787316827160766452036100130381951418371206924241/13566243196123535293013805044511165206216490502596 dimensionless (~0.058035))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[889703707054291392235/18446744073709551616, 1028988792264699668189/18446744073709551616] (~[48.230935, 55.781594]))  [assumptions=77, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=701897376749929579737020102347398653071984401513601/2639837332428943396005405729093786204253528155750400 dimensionless (~0.265887))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[567698988082667/70368744177664, 4541591904661733/562949953421312] (~[8.067488, 8.067488]))  [assumptions=17, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
