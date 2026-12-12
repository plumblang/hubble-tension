# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-9cac395fb765c0eb7516b8775de04753347e1489e09e70a170f7cbd7dcfeb914`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `15c8e31c871733a918ecd06aa129e3490c74a4fac4e4c0b360659dc615c050b9`
- Inputs SHA-256: `ed70cea217354e70228b6a14561ab3ef74895b462495564621c5bd222b634a2c`
- Body SHA-256: `c6206bf3eb519a4c9119f074d1fadf9b5214365b3a98a97b2fbce4662f27597d`

## Experiment `duality_at_claim`

Theory `quartic_early_modified_gravity_at_claim`.
Published fit `world_cup_emg_a`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `quartic_early_modified_gravity_at_claim  declared_domain`
- singletons `b = 0.02249288`
- singletons `cdm = 0.1221721`
- singletons `initial_coupling = 0.01403294`
- singletons `initial_field = 0.3522756`
- singletons `little_h = 0.6963271`
- singletons `log_potential_scale = 2.530718`
- singletons `neutrino_mass = 0.001031264 eV`
- unprobed `M_B, delay`
- unused `M_B, delay`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=27, dropped_assumptions=2, candidate_assumptions=16, price=31
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=31  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=2  met

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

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
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
