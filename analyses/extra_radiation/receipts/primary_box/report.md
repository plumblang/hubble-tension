# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-3200b28bbc88695c73486ceb6724eff7e5b24f490c68645174d03f8f6d2a54ac`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `09bb7141ce0c871e022b2cd8d1941aab51de378f37f4acc6b4d12a74f47f5d48`
- Inputs SHA-256: `b0d215c7db47dae0b052e9c9b206e95f1a44e6d64d166fad18b1864fc2494f47`
- Body SHA-256: `dde7de46a174762e29733012ba523eeec3a7aa3a54ea7f17c0dd8f480735785b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=11, price=17
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=171563711472344724451228013258732173535/1361129467683753853853498429727072845824 dimensionless (~0.126045))  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=242112506954977223222544235441908474682313/21778071482940061661655974875633165533184 dimensionless (~11.117261))  [assumptions=7, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=66309294658876367462851694852704786746596195134096/17546268643501066594384829549442249975819178392441 dimensionless (~3.779111))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_backbone::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=41, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=57092208651657006547312851310701661656640625/805614420296918760987977822599422059403542528 dimensionless (~0.070868))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[8184688493191605/281474976710656, 4092344246596705/140737488355328] (~[29.077855, 29.077855]))  [assumptions=8, ontology=1]
