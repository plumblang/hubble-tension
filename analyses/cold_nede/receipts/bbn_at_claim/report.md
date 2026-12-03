# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-41450de620c63b5eb20fe2364f402797f92c667ac17fdc57683ad1e5904a204e`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `3810d3aa348b1920a8198903de707943019f72016a436d8310b0a249be1f3747`
- Inputs SHA-256: `d6604416c07960c1e36ab746040e7b3150b31bdf6c0b27ce0cdaf6e3cd32101c`
- Body SHA-256: `107eccd1ad5aa1ce8086b64d431aee1a6d7a4534e497a50117c6f2fe582913b2`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=1, candidate_assumptions=3, price=21
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=96114166529986381212396901303137215245966777189729/17616243149583471749733117581098079301701118928900 dimensionless (~5.455997))  [assumptions=5, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=245434163786949640075288986483194553647/42535295865117307932921825928971026432 dimensionless (~5.770129))  [assumptions=9, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=6, ontology=1]
