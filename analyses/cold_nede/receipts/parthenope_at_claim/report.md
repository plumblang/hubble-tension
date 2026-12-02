# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-2076757184913268c90da4511dea9af84121f2770792e4ba726b50d1932e07f0`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `0078a892d133356126db1ea5495fcbb69c83939feb89f087a2f42f67f7bc2706`
- Inputs SHA-256: `4b213bee2aca2a9edd7e44bfaa5febda8dacabb088123eb0d30e6af0148300b1`
- Body SHA-256: `3ee15360a12851bec5482dd04386f857a85db41dafeb5b96e8345494557fe552`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=18, dropped_assumptions=9, candidate_assumptions=11, price=27
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 5 |
| `conflict` | 2 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=280321986187829635327584317025213038899/42535295865117307932921825928971026432 dimensionless (~6.590338))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=297263741528691906100386041290445693165683/43556142965880123323311949751266331066368 dimensionless (~6.824841))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_2018_dh]; joint chi2 >= 21196374177448321931439794153872627898751627892730719184393477933052332192085921546836401/1474560000000000000000000000000000000000000000000000000000000000000000000000000000000000  [assumptions=11, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=72, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1382968076660467/281474976710656, 2765936153321195/562949953421312] (~[4.91329, 4.91329]))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4546304426139753/140737488355328, 2273152213070331/70368744177664] (~[32.303436, 32.303436]))  [assumptions=12, ontology=1]
