# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-f8235823fb275d15afc17de6edfe36a596910710273cd001b8df2991e3e3614d`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `0fa4793cfdb9830f5e04fcc2868c99633507c31cb4392e327c992226f69be210`
- Inputs SHA-256: `2e4859d6cbe7f440932ce681f773d2b8123466da684f7c75f321884eecfcc4e0`
- Body SHA-256: `6a813a29dd6d3a6fd6c091c37e5e9195466c2332532208dce7405df8c2c127e1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=9, candidate_assumptions=10, price=25
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=250507592314507776382515180576128733471/42535295865117307932921825928971026432 dimensionless (~5.889405))  [assumptions=13, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1152467130801891097398005167685152126228369/174224571863520493293247799005065324265472 dimensionless (~6.614837))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=787316827160766452036100130381951418371206924241/13566243196123535293013805044511165206216490502596 dimensionless (~0.058035))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[901360159858553383357/18446744073709551616, 1040645245069081459117/18446744073709551616] (~[48.862832, 56.413492]))  [assumptions=76, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=701897376749929579737020102347398653071984401513601/2639837332428943396005405729093786204253528155750400 dimensionless (~0.265887))  [assumptions=13, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=1659649743962401/208783518697500 dimensionless (~7.949142))  [assumptions=16, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
