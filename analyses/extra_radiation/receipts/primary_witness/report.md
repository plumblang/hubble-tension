# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-5fbef3765cba211dc1ba0295e4d348bdaeba618cbe536e166b9da970849d3993`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `d588ce32a86ead3e13e18f3ae110fa8124453e6ce58feb53eb367951254b37d1`
- Inputs SHA-256: `7fd5a33716715f5fc4581205f3d890d93f824dc6e27ed52900f2b342fc7ce3b5`
- Body SHA-256: `19ceeefac542a52bc895ff67bd722b4e3432ff01d97da58f9b2a598188be8c13`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=10, candidate_assumptions=11, price=19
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
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=4431859763191328523130182893247461005540862575009/3480488797928339958032453908122230903401179636036 dimensionless (~1.273344))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=61, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=13026398232562276955421491668346961085546875/100701802537114845123497227824927757425442816 dimensionless (~0.129356))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4404359269870559/140737488355328, 8808718539742909/281474976710656] (~[31.294855, 31.294855]))  [assumptions=10, ontology=1]
