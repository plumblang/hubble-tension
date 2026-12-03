# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-fbedffabd99eb508dc6a85de8f0cbe6724c3dbcadd4e35464dbf6af84fdd4219`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `1a7461d55d3aaff0b17b1de28db8e70b675f84cc11f0c1205a40076b5e89d8bc`
- Inputs SHA-256: `e594c62857a4a4f3fde3c40f3450f63af35b85c5dc2eed376cfb2f0020930652`
- Body SHA-256: `1816c77b8a08d3c8f6af400b93f871af32cf186b501bdd98a511420dd6012a48`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=1, price=7
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
