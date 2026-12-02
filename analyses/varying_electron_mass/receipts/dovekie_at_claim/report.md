# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-bf27c17c9d14c1125da270e6ec05c16c9a8b14f6889d43e9e0fd1cce9e1407b3`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `62cc58b812bced2e5fa08bdde3af982f506dec8ac358b9eca482f5b924bd4557`
- Inputs SHA-256: `5b8f2f9b669c79eb2ef634dd28f6532533ea7ca3af634aed960024fcda327ca3`
- Body SHA-256: `b68a5ee47b7acc674cc2a4008787fe2569a924e6bf40b156e31807466945cb35`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=14, dropped_assumptions=6, candidate_assumptions=5, price=21
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
