# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-8101d5dbe69462c2324947c0955f39c6ae8bb45a8981054fbdfc025c35ca4373`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `10a248a82e2ac4b2b8c6e6f67890795b91cdab23968340bf7394dc91fea5822d`
- Inputs SHA-256: `6b81bce953f7f0f9c590bba40e497cf225cb7cceeb74a6e0d75f8e0c5bcf444a`
- Body SHA-256: `b23999656a54728003c2f5dbc14025ab61136cb0c274117297a18cdea7512903`

## Experiment `duality_at_claim`

Theory `interacting_vacuum_h_rho_vac`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `interacting_vacuum_h_rho_vac  fixed_slice`
- fixed `b = 0.02237`
- fixed `bc = 0.14237`
- fixed `beta = 0.2`
- fixed `little_h = 0.6732`
- unprobed `M_B, delay`
- unused `M_B, b, bc, beta, delay, little_h`
- missing premises `regime.template_near_fiducial`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=6, numeric_literals=193, dropped_assumptions=2, candidate_assumptions=14, price=201
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=201  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=6  exceeded

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` | `regime` | — |
| `unproved_assumption` | `regime.stellar_clock` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 5 |
| `open_premises` | 3 |
| `tested_domain` | 4 |

Open premises: `regime.flat_lcdm_background`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=14, ontology=2]
