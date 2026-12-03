# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-453fcc6c0e3752f290fecc3dd99f66f89b04d6de39aa89a52aff5844dcd86a43`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `8326f978446baf1f64afeea1e815b3d57e3d00ef6fb85eadcfa2146569952a50`
- Inputs SHA-256: `144aa4150d7d57180cc3074e904dd31a488c1e97f738ce160ad481c2fb2aa362`
- Body SHA-256: `6f1f5ba136228774880e35ea49516eaad040898440e285dd41be7919d3078fae`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=14, dropped_assumptions=9, candidate_assumptions=5, price=26
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7593936580811419/281474976710656, 3796968297139269/140737488355328] (~[26.979082, 26.979082]))  [assumptions=5, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
