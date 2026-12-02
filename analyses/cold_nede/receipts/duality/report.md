# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-9802a5a91acd2c519b0f7ca991dd9d2baefe29bed4b32be7b3c8555213f08a80`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `d74f3ac728389550719dc0556796cbadb3c68a73e774483841a407d415e0beed`
- Inputs SHA-256: `283704a653d665634e35e7e2a7ab41f43babf3ca0546fe06b6fcf6d32c592627`
- Body SHA-256: `929b96fd8f2cf4ce1fd907bd75179036df0637cd4008dc120dea2602a98f1695`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=0, candidate_assumptions=1, price=17
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
