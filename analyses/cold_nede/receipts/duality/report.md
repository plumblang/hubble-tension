# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-b2eefe84988d6e42b6c2da686e5b42ff8bdc17ef4beaad14e15bb3334c0ccf09`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `dcb1a9f43f4621fbbc68de679ad5a50ac9634e988cc3633397c6396d5bce65f6`
- Inputs SHA-256: `b34d73cacb977cf8b9f8f8868ad4e719c0c447909c4656e949713e269b5025cc`
- Body SHA-256: `f7bc842c67c4df3d295c4a76edaee2f671097c5fad576b0ef21f35d8ab7f8ddc`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=0, candidate_assumptions=1, price=17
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
