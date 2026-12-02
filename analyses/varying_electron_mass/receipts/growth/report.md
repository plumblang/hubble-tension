# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-1e54dce63717360b90ce5f545e4409f1ecbb83be2bb1a21bf998bdf3a2ec79fa`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `05694048d800041ca7892c2463dabd0c5c9da1fbe2f7a18ebcc206e27cd41957`
- Inputs SHA-256: `900436ed2c08a5e3a56e80560154279b01937f38745aded553ce9c3a2cc9781c`
- Body SHA-256: `5598cd6bbc59508ba26d5a99a86ab56b0c8cbf5aa7072f815c893d281aa9a7b7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=15
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
