# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-8e367b64b29f717896ecf08c02158744eaecae89151c9588280a3699eff777cc`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `b9ed71bb1453003aca5de2b35356c0576d3ddacb6f8cd3449bc0a6e4aa41b1bd`
- Inputs SHA-256: `2d819695363c6ce5559deb5f93cf249ceef67217035f7354f54545d9296803c5`
- Body SHA-256: `4974e600bba9634d72db817f570291d43b67e1500c9d1e3320702f5f8ccc4f9a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=1, candidate_assumptions=12, price=14
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
