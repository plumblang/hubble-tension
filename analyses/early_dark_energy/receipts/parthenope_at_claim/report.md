# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-bf4f4c5e18dc5de51e269128fc23bbf5416a2e45316370412d05b961230a1ebf`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `a023bf37a74f68c82db94edec12ba0fc7033f3caec1e551bb5926cacc4b67368`
- Inputs SHA-256: `0ae3259f7b8ed529652e9407f2abd72d36ef15e86c1b685388c6634a0484bf2b`
- Body SHA-256: `9ea61b22cb59c2ba563cd65f279b7ab90da022a0c4dc35df800b7695d192ec6d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=9, candidate_assumptions=10, price=23
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=250507592314507776382515180576128733471/42535295865117307932921825928971026432 dimensionless (~5.889405))  [assumptions=13, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1152467130801891097398005167685152126228369/174224571863520493293247799005065324265472 dimensionless (~6.614837))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2=17173911056309579224481628273761981030562935688796111952506614649/6103515625000000000000000000000000000000000000000000000000000000 dimensionless (~2.813774))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[119024320555888000685/2305843009213693952, 136434956207204010155/2305843009213693952] (~[51.618571, 59.16923]))  [assumptions=77, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=701897376749929579737020102347398653071984401513601/2639837332428943396005405729093786204253528155750400 dimensionless (~0.265887))  [assumptions=13, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=1659649743962401/208783518697500 dimensionless (~7.949142))  [assumptions=16, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
