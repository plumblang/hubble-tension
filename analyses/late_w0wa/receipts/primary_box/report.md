# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-ce482aea5ce897bb3328c31a33b7f8177ee1b43595ea5567eb1c3c3857aaffef`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `84fc69c274486db3dbad961b642f8c6f10c87d414840901fe559b2695283d18a`
- Inputs SHA-256: `d8bb5fb83d6a5c07436f1ba7cd25ad9d7a15b69cebe0c91411b67af9b058130b`
- Body SHA-256: `1084e6bb2a386ee2242ababbbe46c712e5b77dad548d6e3ba20f9cf5e3fadaad`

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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=282934928336637768332800826026521372109/5444517870735015415413993718908291383296 dimensionless (~0.051967))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=91026127510889762817767852536969270305/10633823966279326983230456482242756608 dimensionless (~8.560056))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1190423129194977211402113342956793275241211/174224571863520493293247799005065324265472 dimensionless (~6.832694))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=104898019896879074859913576844908623245421/12292700505018901992614407693472626638848 dimensionless (~8.533358))  [assumptions=21, ontology=2]
  - std.cosmology.hubble_backbone::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=54, ontology=3]
  - std.cosmology.hubble_backbone::ladder BLOCKED(IncompatibleConditioning): `r22_projection` is conditioned on `r22_projection_fit` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[5598456298871903/140737488355328, 5598456298872995/140737488355328] (~[39.779425, 39.779425]))  [assumptions=9, ontology=1]
