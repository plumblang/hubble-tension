# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-7fdf636b074ed9b0f3f0bcf1c04abcbdd6fe7d396da436d3947e980ae8b1a09b`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `299f0bacddce43f7b7c46ad8830a396c2cdce69d74d16418cfc6e6cdecb8faa8`
- Inputs SHA-256: `e837d6cdd8edc4dfe025c49018f8d073759f9a9ccc24b8d4f1f57d25f6b671dc`
- Body SHA-256: `c083f50a19d91778bacc28fa7aed20754027a4514a6bb64666b8e7cc3f65235d`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=10, candidate_assumptions=14, price=21
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

9 open: broken_premise=2  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.late_geometry` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 7 |
| `tested_domain` | 30 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.cand.late_geometry`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=73908048514670260624027109417397500233/42535295865117307932921825928971026432 dimensionless (~1.73757))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2245740607483019191149825987532468439091305/348449143727040986586495598010130648530944 dimensionless (~6.444959))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=354573264834800954515250554988554224117/5444517870735015415413993718908291383296 dimensionless (~0.065125))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1059279982020064339795/18446744073709551616, 1059279982020064339797/18446744073709551616] (~[57.423683, 57.423683]))  [assumptions=45, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2046629142125559/70368744177664, 8186516568502377/281474976710656] (~[29.084349, 29.084349]))  [assumptions=9, ontology=1]
