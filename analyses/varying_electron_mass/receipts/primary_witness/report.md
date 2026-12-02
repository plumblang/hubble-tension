# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-a802978c473ff3347ee9afe4390505a8340b6092f48e9689f6b7242c3483f156`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `8d0ba69b865cf9a709a7a42d974c31dcab76d6eb540867d701ecadf63c7a68ae`
- Inputs SHA-256: `06b533432e0fe35f4d17a5270e0617265d78646d98e88d7907b5be9a95480419`
- Body SHA-256: `e57f24fd95238fc11187d68eef32502ccbe16bda78fb4a1d91f682646aa7e616`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=10, dropped_assumptions=9, candidate_assumptions=13, price=19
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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=248792363437424576344965017226523585987/170141183460469231731687303715884105728 dimensionless (~1.46227))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::bao BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1106998872082430873361018652070773284196521/174224571863520493293247799005065324265472 dimensionless (~6.353862))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::deuterium CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cooke_2018_dh]; joint chi2 >= 504800672414273180066059388618948097288768336800881/29678995312342021457276330289265849597721632402500  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::early BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=63, ontology=1]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[2349133405662085/70368744177664, 4698266811325091/140737488355328] (~[33.383194, 33.383194]))  [assumptions=10, ontology=1]
