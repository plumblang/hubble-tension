# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-5791d0602ec4442f7e636b90f192c813c97aa0424061b5208071cf55bdb126a0`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `9433fdceb45ddd460d911d8483658310375ff2469f2f1a0041b5a3f328086b87`
- Inputs SHA-256: `0c8f199e2f3913179f1c90b2ddfb246be319d78b81b4f699fe17628682f6c26b`
- Body SHA-256: `868eed9bd66c6ed12443a955ff6d6f06c7bf96a8e4bd1233e1336cf8a5999466`

## Audit Summary

- Status: `unresolved`
- Next Action: `supply_witness`
- Complexity: free_parameters=2, numeric_literals=8, dropped_assumptions=1, candidate_assumptions=15, price=11

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 8 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=282934928336637768332800826026521372109/5444517870735015415413993718908291383296 dimensionless (~0.051967))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=414049742695465044666594482190859186389/42535295865117307932921825928971026432 dimensionless (~9.734263))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1190423129194977211402113342956793275241211/174224571863520493293247799005065324265472 dimensionless (~6.832694))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=130780676152973071648654721662122366998291015625/22835963083295358096932575511191922182123945984 dimensionless (~5.726961))  [assumptions=6, ontology=2]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=29094907252153600104947641754077746818553713931137885/94497986953695426779196012656664844909183743775735808 dimensionless (~0.307889))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_backbone::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=63, ontology=3]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[1011098850735789/35184372088832, 4044395402944043/140737488355328] (~[28.737158, 28.737158]))  [assumptions=9, ontology=1]
