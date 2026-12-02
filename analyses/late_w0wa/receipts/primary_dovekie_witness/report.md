# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-f635dbbdc578b7fd15f68858fa2ba5a823c5449e25cd716e617b796df08a1a92`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `f3e4cbd4fb98030407b727bfc386a1edc62c8e3e03704a4f6d41c1cc10c6b59b`
- Inputs SHA-256: `90adef0f4b33720098bb15887ba59680095bc9300a6f8f100b109c3f01e5f2ad`
- Body SHA-256: `32d83ce066270e78b27f2c281c95a97b21d536d867551b6f368b9cc385c6bbcb`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=4, candidate_assumptions=18, price=24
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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=337350806874120805159107881669127464167/680564733841876926926749214863536422912 dimensionless (~0.495692))  [assumptions=16, ontology=2]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=424917415480538293102744810158033597821/42535295865117307932921825928971026432 dimensionless (~9.98976))  [assumptions=20, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=4737397614280319109706067474879885707549614421/713623846352979940529142984724747568191373312 dimensionless (~6.638508))  [assumptions=15, ontology=2]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=13321472190384640163691497113609871685354833599561/36940179500808493768231963383265554446276625876900 dimensionless (~0.360623))  [assumptions=14, ontology=2]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=15, ontology=3]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=90, ontology=2]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=25569323947340067129852276901419211277863810129/103118645798005601406461161292726023603653443584 dimensionless (~0.24796))  [assumptions=14, ontology=2]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=429401284/52195879674375 dimensionless (~8.2267e-6))  [assumptions=19, ontology=2]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[529582465524697/17592186044416, 8473319448397039/281474976710656] (~[30.103278, 30.103278]))  [assumptions=15, ontology=2]
