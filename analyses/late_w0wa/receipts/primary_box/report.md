# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-539c38911ea92bbda7b63e4d87c2d77801cb1d904616be174893cf0221d2c065`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `faf0a7955bd4d9115caa42a0dd2da250f94b60b4df7340a1fbd4f9bd0f46ab18`
- Inputs SHA-256: `4935ff1d4ab9d99de6126be390895c826c5e7e59ebfef3f723df31c666a24669`
- Body SHA-256: `2151a6dd09d18900240c6c60a9460ce686aceb011e21569c49c4051969ddd95d`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=7475212439799221456847767275977568897/1329227995784915872903807060280344576 dimensionless (~5.623725))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=5167318989486211117917005713624783124930587/348449143727040986586495598010130648530944 dimensionless (~14.829478))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2.hi=947739740690669239422142470137427795149123/43556142965880123323311949751266331066368 dimensionless (~21.759037))  [assumptions=36, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=2]
  - std.cosmology.expansion::sn_shape UNASSESSED(NoApplicableChecker)  [assumptions=13, ontology=2]
