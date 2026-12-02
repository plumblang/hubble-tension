# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-5dce8cf31be963f056a914df85036a03d403704d14644a7728e27ec2ee8b4e34`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `85480aebc6693353becc9d06bdaff465105c98435fa2bab70560f125b046b7a0`
- Inputs SHA-256: `af68f66cb5ab0d4dfe5da1737e38bb4fb9e53045ba0c1f47e3a057d5246a3da7`
- Body SHA-256: `8bd5bc5e5047c93dcf38476d32b075c019508db05475ab596768a95141f0182b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=9, candidate_assumptions=11, price=29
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=280321986187829635327584317025213038899/42535295865117307932921825928971026432 dimensionless (~6.590338))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=297263741528691906100386041290445693165683/43556142965880123323311949751266331066368 dimensionless (~6.824841))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=96114166529986381212396901303137215245966777189729/17616243149583471749733117581098079301701118928900 dimensionless (~5.455997))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=71, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1382968076660467/281474976710656, 2765936153321195/562949953421312] (~[4.91329, 4.91329]))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4546304426139753/140737488355328, 2273152213070331/70368744177664] (~[32.303436, 32.303436]))  [assumptions=12, ontology=1]
