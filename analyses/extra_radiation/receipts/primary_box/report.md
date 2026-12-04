# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-4624b04b73590b1897eb699f45daf2e9edee91e3e9c5c4c8014dd02edbd8b996`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `1321e61efa0868f08c495b15d385c22c454c1636b6df1a731c4cc60178d2ba60`
- Inputs SHA-256: `16fd50949a3da49cf2bcb99ab3523ee102f3fb28e5e08eb7466b40380b6b1093`
- Body SHA-256: `b385f02b432d5074a32e4eec2e1361bd9a395793806b9af22b7f3c409e624ab8`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=11, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=171563711472344724451228013258732173535/1361129467683753853853498429727072845824 dimensionless (~0.126045))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=242112506954977223222544235441908474682313/21778071482940061661655974875633165533184 dimensionless (~11.117261))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=66309294658876367462851694852704786746596195134096/17546268643501066594384829549442249975819178392441 dimensionless (~3.779111))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=44, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=114184417303314013094187449014044452528515625/1611228840593837521975955645198844118807085056 dimensionless (~0.070868))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8184688493191605/281474976710656, 4092344246596705/140737488355328] (~[29.077855, 29.077855]))  [assumptions=8, ontology=1]
