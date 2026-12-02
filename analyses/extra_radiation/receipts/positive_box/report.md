# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-c446d80d96c2152064dd5ca8312a15bedc6adcb5049dad3087842f18250b6fec`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `d65bb892d34f3acd35d1971b75353545231d144d98474f2a844b1a28464426bd`
- Inputs SHA-256: `d60873448c0781198863ee0608babf313b1c15aaec4114bb515972a5ac845286`
- Body SHA-256: `76f115559cac8142724230475434a0b3aa7103c47e18a3e64c96c38c432d5ddc`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=171563711472344724451228013258732173535/1361129467683753853853498429727072845824 dimensionless (~0.126045))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=242112506954977223222544235441908474682313/21778071482940061661655974875633165533184 dimensionless (~11.117261))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=195053807109291143588269408952132753176603629772516/101744074156220799582602425752944464466800717686225 dimensionless (~1.917102))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=41, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8184688493191605/281474976710656, 4092344246596705/140737488355328] (~[29.077855, 29.077855]))  [assumptions=8, ontology=1]
