# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-7bf5715047e25ae23b1895ed7efc24a8a6cf820463743912a10f84d8f69dfbd9`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `438eb3f2d2bdaf6996a2f6be984b6e685d4ef8903dffc74a65356dd490e37720`
- Inputs SHA-256: `35a4b03972a87cefe806a1026c672a4db50d832d8610c66f732cee979998986e`
- Body SHA-256: `e6a5777bb32ff2f5d594bbde61cc667fbe7ec228d61002eadf1a77f97f18ecff`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=9, dropped_assumptions=6, candidate_assumptions=5, price=16
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[7159624348091665/281474976710656, 7159624348093517/281474976710656] (~[25.436095, 25.436095]))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[469213141277335560081/18446744073709551616, 234606570638728466377/9223372036854775808] (~[25.436095, 25.436095]))  [assumptions=21, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
