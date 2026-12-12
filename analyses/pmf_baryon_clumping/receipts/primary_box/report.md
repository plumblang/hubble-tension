# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-512ebb4f4c4e9fe08b957dbfdd9a88c07f00b0afeb285e6ed3b322164db66d3c`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `6407ec9888538bb2653a92ff33ba65193cbd32dc5122c9ed5eb6d5dfbd7ad794`
- Inputs SHA-256: `d2facc7ba4dc789d5dbf803d757c117a86724d3bf25c75f4bb7899bc932c54ff`
- Body SHA-256: `7e6155a12757af05fdf99a32162c159adb076c4dd76c020c73d7cc8a0d9b3651`

## Experiment `primary_box`

Theory `pmf_baryon_clumping`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `pmf`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_baryon_clumping  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `pmf`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=6`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=1, numeric_literals=31, dropped_assumptions=10, candidate_assumptions=8, price=42
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=42  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=1  met

## Open Goals

8 open: broken_premise=2  unproved_assumption=6

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.mhd_endpoints` | `RegimeApproximation` | — |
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
| `open_premises` | 6 |
| `tested_domain` | 24 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.mhd_endpoints`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=415122067112237335525298757107029637551/340282366920938463463374607431768211456 dimensionless (~1.219934))  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4513054360142477497442859862012453711296339/696898287454081973172991196020261297061888 dimensionless (~6.475915))  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1004031127146645495433/18446744073709551616, 1004031127146645495435/18446744073709551616] (~[54.428636, 54.428636]))  by consistency_graph  [assumptions=38, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[8944424206004169/281474976710656, 279513256437635/8796093022208] (~[31.776978, 31.776978]))  by consistency_graph  [assumptions=7, ontology=1]
