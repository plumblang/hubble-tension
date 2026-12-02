# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-ec9bb26f55ef9508e07d9a162510b73854b06bd6a5b2990ff809ed00c285a046`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `a74580aebd6a17b3e8e4d5ff893fc3e73de192dc0d4f4b7a59c5e2a8d73ebfa9`
- Inputs SHA-256: `6a4804acef0a37b110f540413b486c4906cf929d72e7feb5d56618edc8e0df38`
- Body SHA-256: `8354d8fe3739fe2a0483a88b2abe4c0f2f958d19eacc8d4863ed8e70b3becb3a`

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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=282934928336637768332800826026521372109/5444517870735015415413993718908291383296 dimensionless (~0.051967))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1190423129194977211402113342956793275241211/174224571863520493293247799005065324265472 dimensionless (~6.832694))  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[825610439601639279825/18446744073709551616, 224758411656754180645/4611686018427387904] (~[44.756432, 48.736712]))  [assumptions=39, ontology=2]
  - std.cosmology.hubble_backbone::helium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=2]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[1011098850735789/35184372088832, 4044395402944043/140737488355328] (~[28.737158, 28.737158]))  [assumptions=12, ontology=2]
