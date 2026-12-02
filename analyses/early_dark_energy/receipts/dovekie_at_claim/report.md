# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-ca76e10f7c17e075eac22f1aecec348ef2fc17a762a5ccf3ef1f6305f025f37d`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `18df4bddb58b36f8f5af909b248b443ea9a01e33b72525ff8a2d1b56a03c63cd`
- Inputs SHA-256: `7a5bb932d2dd4c00c2241042dd879202918aea5938f918e4984714a51e4a9290`
- Body SHA-256: `a91e275f21cae562e07cf73cc69c94cdcb7233f083fcab9c16ef4b51d7046561`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=16, dropped_assumptions=6, candidate_assumptions=5, price=23
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 1 |
| `unresolved` | 2 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 67 boxes (search limit 64)  [assumptions=7, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=19, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
