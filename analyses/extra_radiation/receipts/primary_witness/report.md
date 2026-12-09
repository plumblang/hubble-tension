# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-855068bc086419bf145cd7071604b40a2e81ac51ecedf99744b09686e1abb1da`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `8eab8bbfc2255c622339cdd67a138ebe40ff82e458230e70cada049b5565512c`
- Inputs SHA-256: `f276e0dc508f6d0aa6e7bb66f1b83d62880d94a47da20e07d0d57c437a12beae`
- Body SHA-256: `2171c8d70fc2c0d7afb375e66bf695e4bdb2983202056cce0c4104e108be5256`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=10, candidate_assumptions=13, price=20
- Also: `incomplete`, `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02235638308`, `cdm = 0.1146573917`, `little_h = 0.6686827166`, `neff = 2.833508707`

## Open Goals

8 open: broken_premise=2  unproved_assumption=6

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 6 |
| `tested_domain` | 54 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=320864904814973726901508793385535944193/2722258935367507707706996859454145691648 dimensionless (~0.117867))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=141411070341426096480403840068720096717399047/22300745198530623141535718272648361505980416 dimensionless (~6.341092))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=216648266613881678823908608914307691151/170141183460469231731687303715884105728 dimensionless (~1.273344))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=64, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- numeric.gl8_quadrature

- ontology.cand.thermal_relic

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.cdm

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=13026398232562276955421491668346961085546875/100701802537114845123497227824927757425442816 dimensionless (~0.129356))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4404359269870559/140737488355328, 8808718539741267/281474976710656] (~[31.294855, 31.294855]))  [assumptions=10, ontology=1]
