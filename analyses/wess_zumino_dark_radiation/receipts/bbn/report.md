# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-e06089864466f11a0a33bbedd689f0a4e915811f4541e642f1634c5d86d3b07b`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `e8edb87150b7dcd8a821756d0f6ba9145cefd651833e400b36b0bca815d8be98`
- Inputs SHA-256: `fc02997fc58ec0f9d8ea2ec0b785c481632415ff0fbcd93082d2afc0deceb821`
- Body SHA-256: `6813761213f9dd222360593926ba4595f16ed5622c765ab9564c9b64c25f96c1`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=6, ontology=2]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=1677037606537181339547341675460332178365/1361129467683753853853498429727072845824 dimensionless (~1.232093))  [assumptions=9, ontology=2]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=2]
