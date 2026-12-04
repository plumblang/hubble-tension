# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-8d822d4f08df39f921d95f2b497e1caa7ccdb173aded95e92b3f4f16b2d89f6b`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `c367962b5712aa3eb27b5c7e77a4e85d0aebac0a249812b3dff1c7471f602b31`
- Inputs SHA-256: `4f001a8b237a01270808a658074d73b61f778d9af3475bf8cb46df6f02feadb2`
- Body SHA-256: `7521297f52b6a08afd13ef9fa19f1cd7c8f91c057b2e65df1c589699b8915f4f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=6, candidate_assumptions=6, price=24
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718271/281474976710656, 6563353599720075/281474976710656] (~[23.317716, 23.317716]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
