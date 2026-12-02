# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-9ef4516d75b811a64be8da94454ec5cc61926aa0ff71fe72e7dc74250ca6cdae`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `d1281f53e9e0337ab5b8afe051c443ca522cef5fa434677b17371147407b6fd0`
- Inputs SHA-256: `c242573356634b18a50cd1b5e10dce5e88756aa46a38e1df8bc9bae9781f0423`
- Body SHA-256: `6335a84aa7281da8183c7ec9b52f02e2e5ac9395003f0665943a04a83c6cea04`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=320864904814973726901591367073819919059/2722258935367507707706996859454145691648 dimensionless (~0.117867))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=35352767585356524120101915291010862685444483/5575186299632655785383929568162090376495104 dimensionless (~6.341092))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=4431859763191328523130182893247461005540862575009/3480488797928339958032453908122230903401179636036 dimensionless (~1.273344))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_disjoint_sn,shoes_2022_mb_marginal] force pantheon_plus_disjoint_sn above its budget  [assumptions=61, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=13026398232562276955421491668346961085546875/100701802537114845123497227824927757425442816 dimensionless (~0.129356))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=0 dimensionless)  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4404359269870559/140737488355328, 8808718539742909/281474976710656] (~[31.294855, 31.294855]))  [assumptions=10, ontology=1]
