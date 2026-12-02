# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-a0c06c4f50d77c464f861018212da2435d4ff5dc88e8d9046baccc7f8854479a`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `99e5b905a4222961a7f49de100af4e3a4ce866cd295206fe191f442958ff12bb`
- Inputs SHA-256: `495487b2829cab7f36587ebd6fa7ce919f32eabafcf36e4e8ccb4e3bf1212a9b`
- Body SHA-256: `b0f8f99f9651c2ab0bd12d578c5178ad27f322c65bbaeda32c65fb05c43c956f`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=2, numeric_literals=190, dropped_assumptions=2, candidate_assumptions=16, price=194
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `blocked` | 1 |
| `compared` | 5 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=315274408720238341705578850815689488195/680564733841876926926749214863536422912 dimensionless (~0.463254))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=58260014921098853937302910699870850777/5316911983139663491615228241121378304 dimensionless (~10.957491))  [assumptions=17, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=573299754681551756941864088906092476968734029/89202980794122492566142873090593446023921664 dimensionless (~6.426913))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=105509067357473770487302087197108070879405/49170802020075607970457630773890506555392 dimensionless (~2.145767))  [assumptions=23, ontology=2]
  - std.cosmology.hubble_backbone::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=65, ontology=3]
  - std.cosmology.hubble_backbone::ladder BLOCKED(IncompatibleConditioning): `r22_projection` is conditioned on `r22_projection_fit` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=16, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[8124810003744857/281474976710656, 1015601250468333/35184372088832] (~[28.865124, 28.865124]))  [assumptions=11, ontology=1]
