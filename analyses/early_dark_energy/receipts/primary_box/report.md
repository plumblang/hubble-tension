# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-66e28031b3cce6e256708a0ce5f887b323fb2695a82ec0f43ca77481e38d1286`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `a85f8a6a49eed805bc8a6f9127fc5fb1f513cba5d2fa226d900ff4f842d99233`
- Inputs SHA-256: `60971921b6803b5f0d3901903b8d93ead440d56d9fa4da555aa38174a3243d8f`
- Body SHA-256: `8e27fde8b978fbb7bac29425dd896a6b9500bd316df59fe52226b1cb21d3ee82`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=9, candidate_assumptions=10, price=22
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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[1009404417304853693299/18446744073709551616, 535321406379819095301/9223372036854775808] (~[54.719923, 58.039663]))  [assumptions=36, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=7, ontology=1]
