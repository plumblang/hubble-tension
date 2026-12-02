# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-e7bd73376b767d228cf90c6eb44ffefa42920c046e7da74b2b2830090e56afc7`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `b1f45935c54b459312d515b850dbda3d2a7967fdd62d300aac89f3a1b817f507`
- Inputs SHA-256: `22abefd3ae34123f07e3b3a0d0d9de335157b79d21ef0f39c5b5f8b7b6a8f1ff`
- Body SHA-256: `caff24644646bffe2289784a3a837131cd20e19e2a799f4482ecbe8957f0ce2f`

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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=282934928336637768332800826026521372109/5444517870735015415413993718908291383296 dimensionless (~0.051967))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=51752622992287670721343158995475035127/5316911983139663491615228241121378304 dimensionless (~9.733587))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1190423129194977211402113342956793275241211/174224571863520493293247799005065324265472 dimensionless (~6.832694))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=36274669532122492172299789650887267662113/12292700505018901992614407693472626638848 dimensionless (~2.950911))  [assumptions=21, ontology=2]
  - std.cosmology.hubble_backbone::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=62, ontology=3]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[1011098850735789/35184372088832, 4044395402944043/140737488355328] (~[28.737158, 28.737158]))  [assumptions=9, ontology=1]
