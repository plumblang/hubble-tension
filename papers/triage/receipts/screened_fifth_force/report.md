# Plumb Receipt: `papers/screened_fifth_force.plumb`

- Attempt: `attempt-f6ee5d8f14ac478fb2496d7c65ca3b176ca59bd0a3f74cd574657758467fa70b`
- Target: `papers/screened_fifth_force.plumb`
- IR SHA-256: `22bc20922eb76b39de7b15a7a7e473b9a264a71e9d6812ddcfcc81fb51c76117`
- Inputs SHA-256: `fc7227186cc7b98f511d7bdeccc91f4c8796db76951b1e32f7556ec462b5a201`
- Body SHA-256: `655dca788505ab66409277e66076b7a82500e811df9d94bac542bdd35b82ceb4`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=3, price=7

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 10 |
| `compared` | 10 |

## Findings

  - hubble.backbone_t1::bao_desi_dr2 COMPARED(chi2.hi=245284817825951069003124908253517299801/21267647932558653966460912964485513216 dimensionless (~11.533237))  [assumptions=16, ontology=2]
  - hubble.backbone_t1::bbn_deuterium COMPARED(chi2.hi=2126664584345896860801460516156802221685791015625/411047335499316445744786359201454599278231027712 dimensionless (~5.173771))  [assumptions=11, ontology=2]
  - hubble.backbone_t1::bbn_helium   COMPARED(chi2=81/289 dimensionless)  [assumptions=12, ontology=1]
  - hubble.backbone_t1::chronometers COMPARED(chi2.hi=273504677020665014597476797203946894186237/43556142965880123323311949751266331066368 dimensionless (~6.279359))  [assumptions=11, ontology=1]
  - hubble.backbone_t1::cmb_ladder   COMPARED(chi2.hi=1751617497894394609782323749014706003597/340282366920938463463374607431768211456 dimensionless (~5.147541))  [assumptions=24, ontology=2]
  - hubble.backbone_t1::cosmic_age   COMPARED(chi2.hi=245503780720119355792494353108200418149/2722258935367507707706996859454145691648 dimensionless (~0.090184))  [assumptions=11, ontology=1]
  - hubble.backbone_t1::global_joint COMPARED(chi2=[1159105213718895145177/18446744073709551616, 1186575133826992868071/18446744073709551616] (~[62.83522, 64.324367]))  [assumptions=102, ontology=3]
  - hubble.backbone_t1::growth_desi  COMPARED(chi2.hi=1806255114273968697594972772220067960109375/3823412674723664575474477089103347623919616 dimensionless (~0.47242))  [assumptions=11, ontology=1]
  - hubble.backbone_t1::shear_s8     COMPARED(chi2.hi=1374050092556777667107398114410934679851360543609/52614058943912505055332653977786188707613571547136 dimensionless (~0.026116))  [assumptions=10, ontology=1]
  - hubble.backbone_t1::sn_shape     COMPARED(chi2=[1193541849471011/35184372088832, 149192731183905/4398046511104] (~[33.9225, 33.9225]))  [assumptions=10, ontology=1]
