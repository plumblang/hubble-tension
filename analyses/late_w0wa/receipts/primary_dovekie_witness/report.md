# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-8ff8dc54059fdc5327f0ddf3576796927b635cafcca84d389cde878e4bee3457`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `58ac88da025e4d2b700acc2c20cca9a69a49fb805368a058f4c61d4aa2191c80`
- Inputs SHA-256: `c6e42283f1884deb79b88b4f6bbf00e14c92202dfc460c79aecd2ef483617495`
- Body SHA-256: `31c704ec19c051f2a7f4ee674606469492cf2c3650400fd2141da8d59f5d6a98`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=13, dropped_assumptions=2, candidate_assumptions=13, price=16
- Limits Exceeded: limit price <= 12
- Unused Parameters: des_offset
- Unsatisfied Conditioning: regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 7 |
| `conflict` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=337350806874120805159107881669127464167/680564733841876926926749214863536422912 dimensionless (~0.495692))  [assumptions=13, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=424917415480538293102744810158033597821/42535295865117307932921825928971026432 dimensionless (~9.98976))  [assumptions=18, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=4737397614280319109706067474879885707549614421/713623846352979940529142984724747568191373312 dimensionless (~6.638508))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=1057711289574168914681283110777513722308349609375/137015778499772148581595453067151533092743675904 dimensionless (~7.719631))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=93, ontology=3]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=13, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=429401284/52195879674375 dimensionless (~8.2267e-6))  [assumptions=16, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[529582465524697/17592186044416, 8473319448397039/281474976710656] (~[30.103278, 30.103278]))  [assumptions=12, ontology=1]
