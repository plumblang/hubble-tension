# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-8ffddfc794299b103d31b45a235a9192b310bee2b08010cf27a21925493b30a9`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `05b32330ffdb5602caa4539c6301012a0e3a47beb538b38446239a5f2af2e758`
- Inputs SHA-256: `d475e43186b7e3a3bbd380efbaf9c3d57af663cf6aeb2a3766d5b09f7dc34062`
- Body SHA-256: `ee3b7d378977d431cd76aab9aaebbe2e2f130c68d2d19cd663225031d2283b35`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=17
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 1 |
| `conflict` | 1 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=8, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=21, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
