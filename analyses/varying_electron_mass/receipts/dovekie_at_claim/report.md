# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-e988b4b442e06c5d0cc2a7c18de0a005522c9c734c01e33cde59551c861d75e6`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `2349976ee47587d28bd1d859c28e52f517191af3ca65fb8073f9bda88bda05b4`
- Inputs SHA-256: `9cc884beb0a92b61cebb23794785a6bb38e670ae22a177105fe1c44e845ec494`
- Body SHA-256: `cff1247cd0013ee9b5da08ca681acbf47fbb195c7f5476eb26837323f555eeee`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=14, price=20
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02269756303`, `cdm = 0.1199036898`, `little_h = 0.6949951035`, `mass_ratio = 1.007901667`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=15, ontology=1]
