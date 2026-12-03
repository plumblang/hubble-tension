# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-30f017f4c7d81a2e3b1f2e591954a1e9dd9aee2963dbf395cc9776b24889d3b7`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `618fdcbc67396372735b9281b7515c3e8912e36ac6dfde663092f148c0f3dbe8`
- Inputs SHA-256: `e4498f620d1a7d45ce034d823210049eee7a0595ee80baebbe9a21918ddeabbc`
- Body SHA-256: `f987140aba5def6332f23a8b6cbf407afee71fd5a5f51b3badca8ace14b53079`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=6, candidate_assumptions=7, price=32
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718271/281474976710656, 6563353599720075/281474976710656] (~[23.317716, 23.317716]))  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=2]
