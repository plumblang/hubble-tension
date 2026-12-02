# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-fffc28226ae80872a94eaecf259f1d27d84d823aa1926ddd471eadc8b0698c0c`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `643cbbdff7e0269c6f2053677aec34f4a5a3437a06370dde9bfffe18194dafb8`
- Inputs SHA-256: `a782599d3062581b833101023378dddc47b6887e1f7cbc703b3adf9dc5a9f614`
- Body SHA-256: `92d7d30db9ec7cf8061b42369219fb7e6a7e6aa029cd2564208e3d7a61f3cbca`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=9, candidate_assumptions=10, price=23
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 5 |
| `conflict` | 2 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=250507592314507776382515180576128733471/42535295865117307932921825928971026432 dimensionless (~5.889405))  [assumptions=13, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1152467130801891097398005167685152126228369/174224571863520493293247799005065324265472 dimensionless (~6.614837))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::deuterium CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_2018_dh]; joint chi2 >= 166275624129928642502575417816106815936279296875/12845229234353638929524573725045456227444719616  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=77, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=13, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=1659649743962401/208783518697500 dimensionless (~7.949142))  [assumptions=16, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
