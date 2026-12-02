# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-aeca5b17c7b96764b4faa2669564f9731764eff85003ecb786df9731ea70bc4c`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `bd28b0d089ccf679151891722cf79fa2549ffb23bc1910464c325d9f6228cd45`
- Inputs SHA-256: `8439ddab21310868fdb732544e192512c2287eb8007df54c4e1a61ff61262e59`
- Body SHA-256: `89bc46aab429aa7ff86ed0b9aeae68eff5915915d3ba1492ee437d887b6e3026`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=11, price=17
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
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=242112506954977223222544235441908474682313/21778071482940061661655974875633165533184 dimensionless (~11.117261))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=66309294658876367462851694852704786746596195134096/17546268643501066594384829549442249975819178392441 dimensionless (~3.779111))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=42, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=57092208651657006547312851310701661656640625/805614420296918760987977822599422059403542528 dimensionless (~0.070868))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8184688493191605/281474976710656, 4092344246596705/140737488355328] (~[29.077855, 29.077855]))  [assumptions=8, ontology=1]
