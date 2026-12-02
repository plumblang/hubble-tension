# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-e336b553b1b454365c23d9ea6ace60e79bfd8320e16a7f1f4d3a0937db8143c0`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `fee6d556ab5728a2b6fc00487bba2036700daffe49d6c67af3460fc1df941a19`
- Inputs SHA-256: `aec51533beaecbfbf9c692d8082d0bfa71f6155258f236d8bc20e746113d5d63`
- Body SHA-256: `c07ce08166f5fdeab9806e1e789eddc3bd6539a208f762cd9a69159e92545054`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=0, candidate_assumptions=1, price=14
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_2026_duality_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
