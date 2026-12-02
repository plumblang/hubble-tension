# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-ac262133816f8a71aa65a887673c7ba18fee5d5a7e31b7043b56e0d8deb097c6`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `47b1e8706e24049f02e2a321c5d9ee8e20665f65c138083fa18ea79e26e1c750`
- Inputs SHA-256: `796282025ae54b526f842fa0f06cabe5f03008f9a4bc935d5c4ca4036125a5b0`
- Body SHA-256: `e9a6481bc02af7531ebc3d36c13b849816d2fa7b2d2c9e13a4b234a311d92ebe`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=10, candidate_assumptions=11, price=24
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=248792363437424576344965017226523585987/170141183460469231731687303715884105728 dimensionless (~1.46227))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1106998872082430873361018652070773284196521/174224571863520493293247799005065324265472 dimensionless (~6.353862))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=209775152648018354359278441662706184120736939935201/343563551252952450527517843553520061459045345552900 dimensionless (~0.610586))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_disjoint_sn,shoes_2022_mb_marginal] force pantheon_plus_disjoint_sn above its budget  [assumptions=61, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=183358442572162461744705519930357967623153642352849/659959333107235849001351432273446551063382038937600 dimensionless (~0.277833))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=0 dimensionless)  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2349133405662085/70368744177664, 4698266811325091/140737488355328] (~[33.383194, 33.383194]))  [assumptions=10, ontology=1]
