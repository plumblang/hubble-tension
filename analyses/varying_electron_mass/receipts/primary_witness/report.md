# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-3cbbdfa656153026d6d215455a7f55c952cdeaad1ba8ca9ccd934f301a2ff50b`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `76a38fd3d06b02fb31601bc7a292fd80994ea8dc016cca508e8ccb752bdf3e25`
- Inputs SHA-256: `ddf1cb48a88ca2a865e1072056280efd7901a7eeac3406e13dd7917f7408558b`
- Body SHA-256: `a61144aece3707447b3f56fbd12464100e46b2887c76c26f0574c572c5a15759`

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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=248792363437424576344965017226523585987/170141183460469231731687303715884105728 dimensionless (~1.46227))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1106998872082430873361018652070773284196521/174224571863520493293247799005065324265472 dimensionless (~6.353862))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=209775152648018354359278441662706184120736939935201/343563551252952450527517843553520061459045345552900 dimensionless (~0.610586))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=61, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=183358442572162461744705519930357967623153642352849/659959333107235849001351432273446551063382038937600 dimensionless (~0.277833))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[2349133405662085/70368744177664, 4698266811325091/140737488355328] (~[33.383194, 33.383194]))  [assumptions=10, ontology=1]
