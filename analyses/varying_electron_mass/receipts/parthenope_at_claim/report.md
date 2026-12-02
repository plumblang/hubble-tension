# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-db7a906a82d27e0aa4a2e40c9a18ac7c6a8eaa2c4b2f9a52ac505fce2b183c15`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `886812eff0b8187c7f700b9aff498aa846372ad34680ee239f233e9b9a0a0fb8`
- Inputs SHA-256: `7004d07b44bbf3ccb50606f0717096994fb924148e76fa49980590a9f92ca822`
- Body SHA-256: `6ee6f0525449d23f530270d1c54c9875462661fcc13d193575cfbab0781128f9`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=13, price=20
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
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2=4938476402013111714911639388919373575216745904299302881182931105216989907072037150290933004602345064667885757771647367127058737896113904649/1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 dimensionless (~4.938476))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=63, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[2349133405662085/70368744177664, 4698266811325091/140737488355328] (~[33.383194, 33.383194]))  [assumptions=10, ontology=1]
