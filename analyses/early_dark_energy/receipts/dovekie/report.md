# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-9c9fd7dfbff9c09c4778ff73915f0c2fa0a8c059a3ee10e2585bc9cd75fcc318`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `f9a2f66f670bab7f342b88fb76faea3672fa948c8c0831a9db617438ab2b6eac`
- Inputs SHA-256: `81b98b27c825c21e5c6848281811338afcff2ea7a59432c9d3041acfd0c1e64d`
- Body SHA-256: `1d2c664da7f24ac0969b441deb07670550fea9abbd0aa453c85f011fa1c2ebd5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
