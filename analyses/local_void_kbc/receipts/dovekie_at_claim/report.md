# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-33e513d0a37a8c5939e556c52c475dd6da89858fb3823c372af3a4210aa2df5f`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `24a74c7fc9335f4ab6a35734bf4041e9efbea9c8521bd31145a10a9349e519ec`
- Inputs SHA-256: `bb2a2fe08c422cfa959e592fc51c8de41d949ea34ce7905e4db397943c8b3dfb`
- Body SHA-256: `c8c42a4e664c8ac6e65cd0fc3fbe441eca4368882c8547d072a93707ad358a8b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=12, candidate_assumptions=1, price=21
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: calibration.dovekie_split, calibration.shoes_2022_baseline, ontology.cold_dark_matter
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=6, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=12, ontology=1]
