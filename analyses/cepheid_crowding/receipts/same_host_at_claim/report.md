# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-19f7ba2d55976cdf84aae01680e719a8240221c941b5fa0c00f3ceecdc50b563`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `1984ffa7e8ede5df9840f9c61966c87ad9a8cffa7fd4738592468fcff7a2ed0c`
- Inputs SHA-256: `b680d4dbd63c1efcd431b4a154cb1be9972e946d411d61ff49a6735802fc97cc`
- Body SHA-256: `2762cde1397823ac6c5415d4ef0ee3af724c83e544376797964fa5c27f641f29`

## Experiment `same_host_at_claim`

Theory `cepheid_crowding`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `sigma8`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `cepheid_crowding  fixed_slice`
- fixed `fraction = 1`
- unprobed `little_h, b, bc, M_B, delay, sigma8`
- unused `fraction, sigma8`
- missing premises `calibration.n4258_only, regime.paired_stellar_reduction`
- premises `open=1`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=2, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=5, price=7
- Study admission `within_limits`
  - std.cosmology.same_host  price <= 12  actual=7  met
  - std.cosmology.same_host  free_parameters <= 4  actual=2  met

## Open Goals

2 open: broken_premise=1  unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | grant `calibration.n4258_only`, `regime.paired_stellar_reduction` through a reviewed prediction or rule for `cchp_r24_ceph_minus_trgb` |
| `unproved_assumption` | `regime.paired_stellar_reduction` | `regime` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 0 |
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 1 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=0]
