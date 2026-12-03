# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-a9e33edf85120852b9e60a2c0135af518a0ba876711ca6b73d622e0d832b78fe`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `816488885b66524897eadc56303a58ad9a75b98f8e6797538c463d0064b56e1f`
- Inputs SHA-256: `60a799f02070ff131fd9af6e6f07cf9a241d38af0268764c9aa1a5aa5657d94e`
- Body SHA-256: `5b0daa94c7cbae5554f0212ac998e02facc9edde0ee47c92bd9f00d13bfbf50d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=28, dropped_assumptions=10, candidate_assumptions=13, price=38
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=80601242093941698838813513233207127449/10633823966279326983230456482242756608 dimensionless (~7.579704))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=14, ontology=3]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=147619839670416861965610314881073814969243/21778071482940061661655974875633165533184 dimensionless (~6.778371))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1119497134702731017053195095319465161414571018465441/1378210585606157779965816448461971202713949624202500 dimensionless (~0.812283))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=72, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=740550371490122653277433918387742671830335424029609/2639837332428943396005405729093786204253528155750400 dimensionless (~0.280529))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6060261474316473/1125899906842624, 757532684289627/140737488355328] (~[5.382593, 5.382593]))  [assumptions=17, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4641330856196741/140737488355328, 4641330856197657/140737488355328] (~[32.978639, 32.978639]))  [assumptions=13, ontology=2]
