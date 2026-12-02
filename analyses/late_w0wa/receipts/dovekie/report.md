# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-f111d8d9cf2c26a7cd8524f3a5b3daa73a87ddedfaef34cf20be26f53e93a7e5`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `b8fb556544afcb0c8c301a8a0e077d30434e8d8efec29566e9a12d3201242178`
- Inputs SHA-256: `62d4cb1b653fa26afb9c8ac04f4f8af9943896b15f4ad3a7b2c30ea73b99dd59`
- Body SHA-256: `73a03c2fb732ff0ade4ea12982e40d1d033ccbbe3e094d0ee3c86eaa70063ce9`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=7, numeric_literals=190, dropped_assumptions=0, candidate_assumptions=9, price=197
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.dovekie_split

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 COMPARED(chi2.hi=91026127510889762817767852536969270305/10633823966279326983230456482242756608 dimensionless (~8.560056))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2.hi=1756388593968286864010914760902304195832526089206349/185013932074133622892584356659315887583359139840000 dimensionless (~9.493277))  [assumptions=29, ontology=2]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
