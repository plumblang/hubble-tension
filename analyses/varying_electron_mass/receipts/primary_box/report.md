# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-c74a741908cb67dddb4b36becbc88cf2d8eecc34f6a7e18f2c344a291511d812`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `e4f6d516f21f159a4d88e0cec448ae0df1a4249353a19f1caa7848403b6fc387`
- Inputs SHA-256: `a0c889d8961ea1a7e9098b75ef280ab1ad2287e47c8e97704f3bfd801ede7fd2`
- Body SHA-256: `0ea04f7f827e9c6501ec05a291ef83e86904f8c55a225d1e4fd552a942eb14e7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=6, dropped_assumptions=9, candidate_assumptions=13, price=17
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=147816097029340521248059452843683516335/85070591730234615865843651857942052864 dimensionless (~1.73757))  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=2245740607483019191149891111065436003270327/348449143727040986586495598010130648530944 dimensionless (~6.444959))  [assumptions=7, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=316326566188318141484606271390732475482451573129/328837868399453156595829087361163679422584822169600 dimensionless (~0.000962))  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[234680066668274313305/4611686018427387904, 1039753539375788374131/18446744073709551616] (~[50.888128, 56.365152]))  [assumptions=39, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[8188130398850127/281474976710656, 8188130398851921/281474976710656] (~[29.090083, 29.090083]))  [assumptions=8, ontology=1]
