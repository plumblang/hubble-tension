# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-e63464bf5b580b578f2909b5c91997010e55fba628c05418285ebc62f8b082d6`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `a57345d30736f8f192eb9d7ca8085b91f550133280735eeef4ce9424da2c2141`
- Inputs SHA-256: `6d55510ac9f774a4695e79215095ee54ae74e2716c37518e27ea9cd68f904899`
- Body SHA-256: `c9703b173963a9c07e06180e0969b1b9a0d212d3ee1886fd1a6dec918c743c21`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=99, dropped_assumptions=0, candidate_assumptions=3, price=101
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=6, ontology=2]
