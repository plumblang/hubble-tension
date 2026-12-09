# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-c836d448ac8d134ba987cd2841012328ae7f28ab3b65675e9919c8064949e97a`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `a9cbb8c7f4799ed6832c4b7589e8177db9c3c55ce17afdca5367546941f468dc`
- Inputs SHA-256: `0416a4d572853e77ea3af1dc0b5cd167c1a573d92f29c68693700b5870e1f3cb`
- Body SHA-256: `f506056ca642ca7305a33b76ddf47ae6f1d33065b926961a4568b44814a9f9c4`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=2, candidate_assumptions=13, price=15
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02269756303`, `cdm = 0.1199036898`, `little_h = 0.6949951035`, `mass_ratio = 1.007901667`

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 4 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
