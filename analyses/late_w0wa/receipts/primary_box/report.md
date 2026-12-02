# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-dc4d1455532fd4cd80248be12f5cd10a2d8d0f19a9205aa2cc3e2a3a3c14c03c`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `0b071642e5fba8462b06729f0eef955fc489199fbd3656bb98b5c2fe2fe9dd31`
- Inputs SHA-256: `86bd3fd131870b989188e6b802f5e250506e98a483357186eec0a99cca318503`
- Body SHA-256: `897ea1d666561affce6705c47a060a631b77a67037a8c57ef1fb8cfcae25842b`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=11, candidate_assumptions=11, price=28
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 4 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=7475212439799221456847767275977568897/1329227995784915872903807060280344576 dimensionless (~5.623725))  [assumptions=14, ontology=2]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=5167318989486211117917005713624783124930587/348449143727040986586495598010130648530944 dimensionless (~14.829478))  [assumptions=12, ontology=2]
  - std.cosmology.hubble_backbone::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2.hi=947739740690669239422142470137427795149123/43556142965880123323311949751266331066368 dimensionless (~21.759037))  [assumptions=36, ontology=2]
  - std.cosmology.hubble_backbone::helium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=2]
  - std.cosmology.hubble_backbone::sn_shape UNASSESSED(NoApplicableChecker)  [assumptions=13, ontology=2]
