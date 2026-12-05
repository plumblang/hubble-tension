# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-ffb9d80bdcc6f29815bbd901ef54a801482ad31ab7437c549e6971d3bf33eacc`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `1dd52118d4961695e0e3ed4f16915676413136fa683ba2ff05aa8ba46792a740`
- Inputs SHA-256: `639fe1efa3869c042e2184337a311ff73861076afb085799ee2ea2e1913c9f55`
- Body SHA-256: `e357377b0b94784de9da249bb8d199c57eedf97572f916f0eb59cc529d17b388`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=23, dropped_assumptions=6, candidate_assumptions=16, price=33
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718271/281474976710656, 6563353599720075/281474976710656] (~[23.317716, 23.317716]))  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=2]
