# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-97499bdefbd84e631edace466b14cc9bfeb255fc8dc898fff5a57467112b7c5a`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `b37cfd5f54ae0ea24e47e89db44d5fca5e1076836d0c725f783535e4a9b77288`
- Inputs SHA-256: `8e5175535be5ca6b990ad84687babeb51e2b541bc2ba87ee8dac9caadc78f302`
- Body SHA-256: `e8d8f4d45aee3dd870a1a4df07bc34f47bca012ef27d505719c9c60efb05bb82`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=1, candidate_assumptions=13, price=19
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=1677037606537181339547341675460332178365/1361129467683753853853498429727072845824 dimensionless (~1.232093))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=1]
