# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-2b8d62943c72c240cba11db94cdf66ae7e6559b84fc4fcfca085e9ec1e583864`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `8bda067718fe6120bcd87e72b04cf52701f64c286d2eecab73f70184dff9dcc9`
- Inputs SHA-256: `8ca3e5436736e80182d70795063f108dd42e91d1a5bc72ee7576d1e5945183b1`
- Body SHA-256: `b9498021e40f5a6fd26c36b992dddfaef73afbad6882612cbfccd688ff797c5a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
