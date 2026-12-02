# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-dabe5d917974162690dc2b85ae971bce97af69884bb679dc83cc773ec29830c0`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `2f4064360b12d05dd8c4dab4d55866f371abb39c77fd4cc759aca9bd1fe64943`
- Inputs SHA-256: `d452976c1afde77bb067291fc9df8af360c9e5d62f58fad8a2dcf646edf01412`
- Body SHA-256: `e9cd9908b574c524512a398275c1108d60b13111b8439c25e7c5acdf465bea80`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=99, dropped_assumptions=0, candidate_assumptions=3, price=101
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
