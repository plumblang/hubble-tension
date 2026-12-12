# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-28684d2e234b1aba2b94bba5fc86300ab9e1b6af9d7cb684b9096d8926187b6b`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `6e4fb90eb03febab774a0e573203a4b5d1876a17ffbc2b2bff9a7c37956cf277`
- Inputs SHA-256: `794c0b13ef7e2cc6b6f19d6b4b9181440cfd011b0a7478dae603d165ba09c908`
- Body SHA-256: `c0f80e334b967ffbf7cd05d5c1fd658624ad977e31a5d7a20d86af219fb91ecd`

## Experiment `duality`

Theory `pmf_baryon_clumping`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `pmf`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_baryon_clumping  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, pmf`
- unused `pmf`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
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
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
