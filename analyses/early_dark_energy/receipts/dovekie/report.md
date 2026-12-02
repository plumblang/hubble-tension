# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-85235d050e34c40cb9e0dd681317e537590f6ed423d926f3499edbd35dbbf98c`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `f3d2d4ca4d49f05c7f054e7d4e50f84c6fdafa2fe75cf10f2076d5729acaabf7`
- Inputs SHA-256: `5e01803614efe9fc5072dc4c2fb31ebb89c985cef22b1b9b170abf57bffdfe2d`
- Body SHA-256: `8ed4b1d930744dbc50d810a04f801b419e6557cddbfdb1a73fec3c5ee7edbd89`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=20
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[477117224879449579409/18446744073709551616, 238558612439786164169/9223372036854775808] (~[25.864577, 25.864577]))  [assumptions=19, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
