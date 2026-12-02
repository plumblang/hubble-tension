# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-00b4e6336e8c7ed15047a5eb52c5e2a02664b419231d93f9a2c225543fe58121`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `c293dd4df1d007b7ae959381f2fb16b5f726ec887ad7b74f53edd638ef8060b9`
- Inputs SHA-256: `567adca38bd539fc480ac28043a8cf8a28f9e22175f217f4db087537e0b29415`
- Body SHA-256: `d16f01895f2e819bdaf49374fbc3cfaa32b54f0b743e23567b96c38b7251a142`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=6, candidate_assumptions=5, price=14
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[6529559205537521/281474976710656, 1632389801384833/70368744177664] (~[23.197654, 23.197654]))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[427921192094907178897/18446744073709551616, 213960596047512932297/9223372036854775808] (~[23.197654, 23.197654]))  [assumptions=21, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
