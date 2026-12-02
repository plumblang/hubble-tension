# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-b71f3b874f7b4d55fe48d1b033e92765fd0d886c275b9ef447efef0bb5a9b2a5`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `47d1285dc7a5e5b27356804e5114230f746f6bfd31d157f3b88e3de40b169972`
- Inputs SHA-256: `d5bd85ceccd7728350f6ec77123252adab6cdc2d0789e475bb00136a2b09752e`
- Body SHA-256: `6cdf1e6a414e794f5f2ffcc206ca112eef85f4b8c24326348c184459e868283d`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=250507592314507776382515180576128733471/42535295865117307932921825928971026432 dimensionless (~5.889405))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1152467130801891097398005167685152126228369/174224571863520493293247799005065324265472 dimensionless (~6.614837))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2=17173911056309579224481628273761981030562935688796111952506614649/6103515625000000000000000000000000000000000000000000000000000000 dimensionless (~2.813774))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[119024320555888000685/2305843009213693952, 136434956207204010155/2305843009213693952] (~[51.618571, 59.16923]))  [assumptions=77, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=701897376749929579737020102347398653071984401513601/2639837332428943396005405729093786204253528155750400 dimensionless (~0.265887))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=1659649743962401/208783518697500 dimensionless (~7.949142))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
