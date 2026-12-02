# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-7ee0c268693a973df5d5ccde69bfa1fb4992ec8ff6cb2746c2993306fb848ab0`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `e4dcd557fb3bc79a110ec47fa72b296327b33bb0352e76a50cb8bdb09dfa72f5`
- Inputs SHA-256: `d617a78cbd5d8f11df155c6266d5aa3f2c08d141ee2bb361615db45631a66ec6`
- Body SHA-256: `b216be1f26589f32f1508a41ef6ebdfcd53f7e1919c29d48e92ce61c60611029`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=12, dropped_assumptions=12, candidate_assumptions=10, price=24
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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=320864904814973726901591367073819919059/2722258935367507707706996859454145691648 dimensionless (~0.117867))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=35352767585356524120101915291010862685444483/5575186299632655785383929568162090376495104 dimensionless (~6.341092))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=4431859763191328523130182893247461005540862575009/3480488797928339958032453908122230903401179636036 dimensionless (~1.273344))  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=60, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=13026398232562276955421491668346961085546875/100701802537114845123497227824927757425442816 dimensionless (~0.129356))  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4404359269870559/140737488355328, 8808718539742909/281474976710656] (~[31.294855, 31.294855]))  [assumptions=10, ontology=1]
