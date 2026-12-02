# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-ca671ef77c91981a9e889a49826ad3fcf67561f729edf5501188b112d3e758f9`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `a0b5d4587b3f2a5aab8ad0d96a4cfa83444a13df9d51bcfdbaa44d79be1f0236`
- Inputs SHA-256: `1666d6a3c82d463570c450c860e9c0c89c323d2f817ec597b22efd3428b51df2`
- Body SHA-256: `3bcc029536539eae88682d0fa1d3fbe5b4cb9cbee5cd61e825043d410f5be3d1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=9, dropped_assumptions=6, candidate_assumptions=5, price=16
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 2 |
| `compared` | 2 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7159624348091665/281474976710656, 7159624348093517/281474976710656] (~[25.436095, 25.436095]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint BLOCKED(UnknownDatasetDependence): `des_dovekie_split_sn` and `shoes_2022_mb_marginal` both read the opaque lineage tag `benchmark.sn2001ah_event`, so the joint comparison would count it twice  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
