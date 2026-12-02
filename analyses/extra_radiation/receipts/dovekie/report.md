# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-0018135ebd72140d09deed65ee1d844f9dac9bdbda0d3f009e848a3c36b1829c`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `dab20f941373a261735ae44f206bd7cf9bc53d4ebb97be5f400c629460cc0c4b`
- Inputs SHA-256: `578cc625678da2965ac21200e92e6dd7484ffe2f58299217623e5fc8c94baf75`
- Body SHA-256: `6f18f5f68b0e672d996fa30b7a65b70431c5cbaca5638065ca67a9eee082aa9f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=6, candidate_assumptions=5, price=17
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
