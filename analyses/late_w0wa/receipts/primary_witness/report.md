# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-7f389ec196207d41ec01920f829ff7f34115302f60c3d2e0e49d221ae602115a`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `38e935101e5cbe0794ed79fcc68abb536747cac84cdbc431bf53e0832102fa22`
- Inputs SHA-256: `9638b5aeacf80f03362627da5c4ccafc3a16b2902f17bbd599186323f7389585`
- Body SHA-256: `f97c7e7925dadbf0db49ea5698ab18dfc48f6d03d94e0b5b5d7a86851ae0b31f`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=13, dropped_assumptions=1, candidate_assumptions=15, price=14
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 8 |
| `conflict` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=223488855016941002379450468034964292993/680564733841876926926749214863536422912 dimensionless (~0.328387))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=216505089373010450626570036746715902619/21267647932558653966460912964485513216 dimensionless (~10.18002))  [assumptions=17, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=72877599876115930611651802024511531903630637/11150372599265311570767859136324180752990208 dimensionless (~6.535889))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=108820893569406285097193078786122235085878558199841/54426002950663949463350970964572794336382015648516 dimensionless (~1.999428))  [assumptions=12, ontology=2]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=54859517497196409898988881012003074823518517186902269/94497986953695426779196012656664844909183743775735808 dimensionless (~0.580536))  [assumptions=17, ontology=2]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=93, ontology=3]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=15, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[1025200667136299/35184372088832, 8201605337092183/281474976710656] (~[29.137955, 29.137955]))  [assumptions=11, ontology=1]
