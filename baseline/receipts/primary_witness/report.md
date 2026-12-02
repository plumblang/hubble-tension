# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-216d6bd8fcb3f6a348d611fad281c08809fb64359ae94dd6e0b4ab93af49bceb`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `ada73f7f53438b488f6e5cb1e5f501c1c467eca0c51784b05846a6e3f525593a`
- Inputs SHA-256: `9454acd11b95d70352445392a4591dd0e1c7179839b37a44d92d6ed2b77c04ea`
- Body SHA-256: `8a5b45c58a8a119ec478f0f3ac8c6b87a963df789b0013f85f181c71247277df`

## Audit Summary

- Status: `unresolved`
- Next Action: `supply_witness`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `compared` | 6 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=125166320811138112240729712316246909537/1361129467683753853853498429727072845824 dimensionless (~0.091958))  [assumptions=9, ontology=0]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=246487564065750248615162548872328508963/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1093889967359250083968947659861236688252013/174224571863520493293247799005065324265472 dimensionless (~6.27862))  [assumptions=8, ontology=0]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=114526799245385925738784824438024771534743/12292700505018901992614407693472626638848 dimensionless (~9.316651))  [assumptions=20, ontology=1]
  - std.cosmology.hubble_backbone::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=66, ontology=2]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2.hi=12419984770062795762526808085765151109318727636431813/2220167184889603474711012279911790651000309678080000 dimensionless (~5.594166))  [assumptions=13, ontology=0]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=8, ontology=0]
