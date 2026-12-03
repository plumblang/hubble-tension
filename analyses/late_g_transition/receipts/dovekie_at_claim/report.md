# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-aa0970e9bee110e7113dc01bf9199d4ad8d798abbddb15f5667fd9f5ef79d0f3`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `12a838b96bb927d02448578e3edd0d5b994ad2120c5e6d4be1bc09e67539eabd`
- Inputs SHA-256: `de28b6bff7c0c44b79e25d584f39092ff5d82e468108619e9064af1a57b82634`
- Body SHA-256: `b08e407e9fa9b82d87264c16989a3eaa65b03b88f1c736b23cb07a30e74a3ce9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=4, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6807085701088949/281474976710656, 850885712636345/35184372088832] (~[24.183626, 24.183626]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=10, ontology=1]
