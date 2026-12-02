# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-f36db8d07b4fe3bfd8ad6b43e68178ad0564600b37998f5c64ed18cc8f92320d`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `ecbf3086fe7a33627bf6603204cff3d89c8055577f769b6c827685c310bbd076`
- Inputs SHA-256: `5d418697428ef929c0b8dc4debf4ad327d5e1e2b3b49fc6962c1ba488eff863b`
- Body SHA-256: `30ff9bc192c07e3eea0e06442640f7646575703055c5307fe45746f7af3b3e7a`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=7, numeric_literals=8, dropped_assumptions=11, candidate_assumptions=13, price=26
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 4 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=282934928336637768332800826026521372109/5444517870735015415413993718908291383296 dimensionless (~0.051967))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1190423129194977211402113342956793275241211/174224571863520493293247799005065324265472 dimensionless (~6.832694))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=40, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1011098850735789/35184372088832, 4044395402944043/140737488355328] (~[28.737158, 28.737158]))  [assumptions=12, ontology=2]
