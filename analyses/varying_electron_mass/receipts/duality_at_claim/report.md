# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-b98e553084cf06bb9cd7c3da65424e88168a2ee53e9b93bf391e3af733722b72`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `72233f6e78cac79cb493c266853c95e9d0ec923edc4d81ed99816db71957b1e1`
- Inputs SHA-256: `0c048d6072e8c431504f3176978353055cdcc4e26eb1b4d7c50d0927d8b831d0`
- Body SHA-256: `c64ecc43e346ae2b244ba583bc6598a87680341fc711bc6f7a2023c90887593c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=0, candidate_assumptions=1, price=14
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
