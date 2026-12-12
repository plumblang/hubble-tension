# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-3207b20196df2154301a2cfe6a6885787961187aa8978cd31278fea720803a38`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `326b34f7d5676ab0c164d26f449ff086ec6cdeff9eb2216729781535d64e7b7d`
- Inputs SHA-256: `1df9f400dc83cbb42b36ee8f45d417c742c64b43ae205f29749fda0bfab3941f`
- Body SHA-256: `6769481c86a6ee7830f578bae2245c9f1cec74982519f349bd0a3565793932ed`

## Experiment `same_host_at_claim`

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
- missing premises `calibration.n4258_only, regime.paired_stellar_reduction`
- premises `open=1`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=2, numeric_literals=27, dropped_assumptions=2, candidate_assumptions=16, price=31
- Study admission `rejected`
  - std.cosmology.same_host  price <= 12  actual=31  exceeded
  - std.cosmology.same_host  free_parameters <= 4  actual=2  met

## Open Goals

2 open: broken_premise=1  unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | grant `calibration.n4258_only`, `regime.paired_stellar_reduction` through a reviewed prediction or rule for `cchp_r24_ceph_minus_trgb` |
| `unproved_assumption` | `regime.paired_stellar_reduction` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 0 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
