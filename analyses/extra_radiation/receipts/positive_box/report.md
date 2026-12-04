# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-88b2910c4ea9ec01deabf3310a86d12a779bce04b7a27417ab640c8815a5acce`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `e36d5932cbd124f463131645c01e22e648118fb4aa8c37fc4667acad926290a6`
- Inputs SHA-256: `3e8e40028edd46beb890457c3ad299d0f2a9b04cfe9d8db3248aaf6114e6fc87`
- Body SHA-256: `ed935fd8d46afb334994f394b565a4d776e963afca145e3dab5779663dd9feac`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=10, candidate_assumptions=13, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=171563711472344724451228013258732173535/1361129467683753853853498429727072845824 dimensionless (~0.126045))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=242112506954977223222544235441908474682313/21778071482940061661655974875633165533184 dimensionless (~11.117261))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=195053807109291143588269408952132753176603629772516/101744074156220799582602425752944464466800717686225 dimensionless (~1.917102))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[970214754965343596343/18446744073709551616, 970214754965343596345/18446744073709551616] (~[52.595447, 52.595447]))  [assumptions=44, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8184688493191605/281474976710656, 4092344246596705/140737488355328] (~[29.077855, 29.077855]))  [assumptions=8, ontology=1]
