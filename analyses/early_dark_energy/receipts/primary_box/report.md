# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-7a071a6b20b5e4f7b79348e45c8d28e72c07e84cb35140cc9db60a95f79fdd54`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `718d0f281ba51943f826570236a3d26bb180bfeae8d8907e722ccc7a50931a35`
- Inputs SHA-256: `07b4c9cd35daf92a8d4fc372704323acbe0a660467f110e6f5245aaa4c9babe3`
- Body SHA-256: `2f1303eb4ec1cbb3d636def2987dc61757232543d0d5b2076bc20ef9eb25c3c3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=9, candidate_assumptions=10, price=20
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=130780676152973071648654721662122366998291015625/22835963083295358096932575511191922182123945984 dimensionless (~5.726961))  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[1009828826263914961219/18446744073709551616, 1071067221718699458521/18446744073709551616] (~[54.74293, 58.06267]))  [assumptions=36, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=7, ontology=1]
