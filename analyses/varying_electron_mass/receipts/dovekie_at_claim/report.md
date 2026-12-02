# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-8cad1851c3a256d591c43286bbccbc62be35352d1c96a973c7e3ae9f51a56bfc`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `036298fa84d09645c58c94219ebe154308777e2e0acfd95a1f77f15dbbe4bad6`
- Inputs SHA-256: `fe7156a9ae56503ad0ae2d6a4e7ad9f8d885c1651574a5921ac770fd2fc3258a`
- Body SHA-256: `df823137704cbe435cff892f0eabe325ce67a9e9ab8b18be0d89d50834d0a9d9`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=14, dropped_assumptions=6, candidate_assumptions=5, price=21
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
