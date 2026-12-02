# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-71aecdf7020e694f430e0d450d1e8017b9366d197f4c18c966139f0374c55a9c`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `58d153f1dc8aaa6c93356043ed2f7d13075c27ac1d36522f706f0297fc92f98c`
- Inputs SHA-256: `532857b0d57bcb2476e495d47095bd030e037d48b223b1fe0471e5cb7b78ead9`
- Body SHA-256: `1a0a32f76a2b452a18722ef49483fcb1a24bf58089670dc5f5397f15f277fa08`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=3, price=7

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `compared` | 7 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=245503780720119355792494353108200418149/2722258935367507707706996859454145691648 dimensionless (~0.090184))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=245284817825951069003124908253517299801/21267647932558653966460912964485513216 dimensionless (~11.533237))  [assumptions=16, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=273504677020665014597476797203946894186237/43556142965880123323311949751266331066368 dimensionless (~6.279359))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=112767640158593919909961719902853952785185/12292700505018901992614407693472626638848 dimensionless (~9.173545))  [assumptions=22, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[1149908861505794291153/18446744073709551616, 1177378781613892014047/18446744073709551616] (~[62.336684, 63.825832]))  [assumptions=74, ontology=3]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2.hi=865756650955643868825442436345921586203942482415471/606253652620521055494420419901246300433151229427712 dimensionless (~1.428044))  [assumptions=15, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[1193541849471011/35184372088832, 149192731183905/4398046511104] (~[33.9225, 33.9225]))  [assumptions=10, ontology=1]
