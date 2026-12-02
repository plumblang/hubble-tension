# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-16b30fb23bfb5147d4e56e3fd6d215d0f2b55ef533defa0ba3adb1fe43bedfa7`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `eec15659831d2c10fd24c5662ef5400c929b42b8f294e6bd935074f3c0a6dd34`
- Inputs SHA-256: `b74a0e71d450db91b3b32d980553e870e874b8eb6465b25f8bfb4af4c0d00533`
- Body SHA-256: `5ddeda67d59d3d8b83944b2ae8ca61c09a44bc95642c1059d5916d430c88e845`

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
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=195053807109291143588269408952132753176603629772516/101744074156220799582602425752944464466800717686225 dimensionless (~1.917102))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_backbone::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=41, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[8184688493191605/281474976710656, 4092344246596705/140737488355328] (~[29.077855, 29.077855]))  [assumptions=8, ontology=1]
