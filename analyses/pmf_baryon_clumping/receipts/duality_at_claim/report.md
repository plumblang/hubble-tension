# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-3cbe8675ca75dfd3ce2d660dbdd9f5da0c62eba0fc76d83abae56f46209e5691`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `8bf1e1cd00858184307e9e8d971174a7fc52c77131629e17881d7128f489ef60`
- Inputs SHA-256: `92c2a1eabb0fdcda200b726f13df60a771482835fff7935310c3b626dc05380f`
- Body SHA-256: `d3ad53fd19f617e7784e8580405101efd87cd3f0f37ed148c0618d58e30ecd9f`

## Experiment `duality_at_claim`

Theory `pmf_baryon_clumping`.
Published fit `jedamzik_pmf_shoes_medians`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_baryon_clumping  fixed_slice`
- fixed `b = 0.02279`
- fixed `bc = 0.14199`
- fixed `little_h = 0.6993`
- fixed `pmf = 9.6e-16 T`
- unprobed `M_B, delay`
- unused `pmf`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=1, numeric_literals=31, dropped_assumptions=1, candidate_assumptions=8, price=33
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=33  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=1  met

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
| `tested_domain` | 4 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
