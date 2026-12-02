# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-78586db1b24a3c0ef838d29c29b6e7aabec483633fa249a8818b57cc3266b22a`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `5f30e88a6eb828fd983fd2a5cc5c252880e7e66320df8fd57bab741d8f874dc0`
- Inputs SHA-256: `1bf9faac7dd5a51cd022bdba3d76372a7715f771968d8b82c9af407114dc0de0`
- Body SHA-256: `37fb9eba6bebe84efbfee903e65337ad9efc20b46c9807a0e033ccf1c9a4713d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=12, dropped_assumptions=6, candidate_assumptions=5, price=19
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[7159624348091665/281474976710656, 7159624348093517/281474976710656] (~[25.436095, 25.436095]))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[469213141277335560081/18446744073709551616, 234606570638728466377/9223372036854775808] (~[25.436095, 25.436095]))  [assumptions=21, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
