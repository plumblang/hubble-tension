# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-ac979939634e4add6d11eb8f9dab72d0d7c9ee949d0943a8be0030e0cbd5ce5c`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `8bda067718fe6120bcd87e72b04cf52701f64c286d2eecab73f70184dff9dcc9`
- Inputs SHA-256: `d389b98189c8e9a244c2dcbc0ee32589707476621a16cf5e680b0a21cf45bd8d`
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
