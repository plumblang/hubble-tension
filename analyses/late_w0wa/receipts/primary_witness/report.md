# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-a83c68b06b90f1482de432085b788a282e3f55c6085a25d4a0fdb2ec84f5e26d`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5c19f24c8f69feb0b471916629af08e1c08c7d47087521df8221799211005e83`
- Inputs SHA-256: `961fa18b61d26f6c0335fe9eba89ebb33ca350eb355955101acbe21450578031`
- Body SHA-256: `b4dad8405f4afaa58ddd8e68c43df4c9c544297cbdbbdb8be546bf1b364e95f6`

## Audit Summary

- Status: `unresolved`
- Next Action: `supply_witness`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=1, candidate_assumptions=15, price=8

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `compared` | 6 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=315274408720238341705578850815689488195/680564733841876926926749214863536422912 dimensionless (~0.463254))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=58260014921098853937302910699870850777/5316911983139663491615228241121378304 dimensionless (~10.957491))  [assumptions=17, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=573299754681551756941864088906092476968734029/89202980794122492566142873090593446023921664 dimensionless (~6.426913))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=185813058274971427495848650636381298376397/98341604040151215940915261547781013110784 dimensionless (~1.889465))  [assumptions=23, ontology=2]
  - std.cosmology.hubble_backbone::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=79, ontology=3]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=15, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[8124810003744857/281474976710656, 1015601250468333/35184372088832] (~[28.865124, 28.865124]))  [assumptions=11, ontology=1]
