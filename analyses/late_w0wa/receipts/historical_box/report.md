# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-a7548c5a20df513af89cb149122f0c832f8700c94f1539af9740eaa432b14302`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `51c432bb935c0ef09e688e9db9af2b9ea6c9851da2b7a5ee0e488ba31761dcce`
- Inputs SHA-256: `e0891a51b3f5512b641d38559c586f218626747830ac41bcefdf0c4d72dc958e`
- Body SHA-256: `a11b39e66f92f4ef66c3b511635023a31578120726c4df29de41ef7e27dfbefa`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=7, numeric_literals=8, dropped_assumptions=11, candidate_assumptions=12, price=26
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 5 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=282934928336637768332800826026521372109/5444517870735015415413993718908291383296 dimensionless (~0.051967))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1190423129194977211402113342956793275241211/174224571863520493293247799005065324265472 dimensionless (~6.832694))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[825610439601639279825/18446744073709551616, 224758411656754180645/4611686018427387904] (~[44.756432, 48.736712]))  [assumptions=39, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1011098850735789/35184372088832, 4044395402944043/140737488355328] (~[28.737158, 28.737158]))  [assumptions=12, ontology=2]
