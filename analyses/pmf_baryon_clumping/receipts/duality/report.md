# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-75e6913e80e9a4882c33e7a9dfd661914aec87374c90243239ac7c5e76f0245a`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `5af4f896a20605310886e35336aa5c9759ca1809c5771ef5f02303885bf18abf`
- Inputs SHA-256: `e905070f1d00605b7f4d83dd3afc10c8a7bcf1d83bd3c768f6b9082c2bf66505`
- Body SHA-256: `1efa7f20fa0c4a175797e15cb22659c3c4c51290db5349c7d51d34c341809d99`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=0, candidate_assumptions=1, price=32
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
