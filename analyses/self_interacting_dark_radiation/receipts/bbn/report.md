# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-f46579f38715459da5fc3bdbd0b9f64d5fe29488d3a832dbbebbdddebc5d92f3`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `88d8193ea6d3be50f369c47db00bf4fc09566e67899852f985644c96e8e96cb7`
- Inputs SHA-256: `e17f30e18c4520873536f196ce1ad325851f5476b1c6ec5552a6718e70da4b84`
- Body SHA-256: `f1971f5bbc873ae94ae73f586d4b1e7f3d238166c14d5d92d89d1fcfc6e47edb`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=2, candidate_assumptions=4, price=11

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=310566841727125679501542008962208578134760478784/4768793610620555372543954043571126076935072302225 dimensionless (~0.065125))  [assumptions=6, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=17634191965229692871365483799060757881/2658455991569831745807614120560689152 dimensionless (~6.633246))  [assumptions=11, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
